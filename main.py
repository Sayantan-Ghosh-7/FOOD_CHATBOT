from fastapi import FastAPI,Request
import db
import helper


app = FastAPI()
inprogress_order={}

def track_order(parameter: dict,session_id: str):
        order_id=int(parameter["number"])
        order_status=db.get_order_status(order_id)
        if order_status:
            fulfillment_text=f"The order status for order id: {order_id} is: {order_status}"
        else:
             fulfillment_text=f"No order status for order id: {order_id}"
        return {
        "fulfillmentText": fulfillment_text
    }

def add_to_order(parameters: dict,session_id: str):
     food_items=parameters["food-item"]
     quantities = quantities = [int(q) for q in parameters["number"]]



     if len(food_items) != len(quantities):
        fulfillment_text= "sorry i didn't understand.specify food items and quantitiy"
     else:
        new_food_dict=dict(zip(food_items,quantities))
        if session_id in inprogress_order:
             curr_food_dict=inprogress_order[session_id]
             curr_food_dict.update(new_food_dict)
             inprogress_order[session_id]=curr_food_dict
        else:
             inprogress_order[session_id]=new_food_dict

        order_str=helper.get_str_from_food_dict(inprogress_order[session_id])
        fulfillment_text=f"so far you have: {order_str}. Do u need anything else ?"
     return {
        "fulfillmentText": fulfillment_text
    }
def save_to_db(order: dict):
    next_order_id = db.get_next_order_id()

    # Insert individual items along with quantity in orders table
    for food_item, quantity in order.items():
        rcode = db.insert_order_item(
            food_item,
            quantity,
            next_order_id
        )

        if rcode == -1:
            return -1

    # Now insert order tracking status
    db.insert_order_tracking(next_order_id, "in progress")

    return next_order_id    

def order_complete(parameters: dict,session_id: str):
     if session_id not in inprogress_order:
          fulfillment_text="I'm having a troublr finding ur order.Can u place a new order please ?"
     else:
          order=inprogress_order[session_id]
          order_id=save_to_db(order)

          if order_id == -1:
            fulfillment_text = "Sorry, I couldn't process your order due to a backend error. " \
                               "Please place a new order again"
          else:
            order_total = db.get_total_order_price(order_id)

            fulfillment_text = f"Awesome. We have placed your order. " \
                           f"Here is your order id # {order_id}. " \
                           f"Your order total is {order_total} which you can pay at the time of delivery!"

     del inprogress_order[session_id]
     return{
        "fulfillmentText": fulfillment_text
    }
     
def remove_from_order(parameters: dict, session_id: str):
    if session_id not in inprogress_order:
        return {
            "fulfillmentText": "I'm having a trouble finding your order. Sorry! Can you place a new order please?"
        }
    
    food_items = parameters["food-item"]
    current_order = inprogress_order[session_id]

    removed_items = []
    no_such_items = []

    for item in food_items:
        if item not in current_order:
            no_such_items.append(item)
        else:
            removed_items.append(item)
            del current_order[item]

    if len(removed_items) > 0:
        fulfillment_text = f'Removed {",".join(removed_items)} from your order!'

    if len(no_such_items) > 0:
        fulfillment_text = f' Your current order does not have {",".join(no_such_items)}'

    if len(current_order.keys()) == 0:
        fulfillment_text += " Your order is empty!"
    else:
        order_str = helper.get_str_from_food_dict(current_order)
        fulfillment_text += f" Here is what is left in your order: {order_str}"

    return{
        "fulfillmentText": fulfillment_text
    }
          




@app.post("/")
async def handle_request(request: Request):
    data = await request.json()

    intent = data["queryResult"]["intent"]["displayName"]
    parameters = data["queryResult"]["parameters"]
    output_contexts = data["queryResult"]["outputContexts"]
    session_id=helper.extract_session_id(output_contexts[0]['name'])
   
   # we use like (mapping ) dictionary inspite of normal if-else
    #if intent=="track.order - context: ongoing-tracking":
      #  return track_order(parameters)
    #elif intent=="order.add":
        
    intent_handler_dict={
         'order.add':add_to_order,
         'track.order - context: ongoing-tracking':track_order,
         'order.complete':order_complete, 
         'order.remove': remove_from_order
    }
    return intent_handler_dict[intent](parameters,session_id)






