import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="food_db"
    )


# Order Status


def get_order_status(order_id):
    cnx = get_db_connection()
    cursor = cnx.cursor()

    query = "SELECT status FROM order_tracking WHERE order_id = %s"
    cursor.execute(query, (order_id,))

    result = cursor.fetchone()

    cursor.close()
    cnx.close()

    return result[0] if result else None



# Next Order ID

def get_next_order_id():
    cnx = get_db_connection()
    cursor = cnx.cursor()

    cursor.execute("SELECT MAX(order_id) FROM orders")
    result = cursor.fetchone()

    cursor.close()
    cnx.close()

    return 1 if result[0] is None else result[0] + 1


# Insert order item (Stored Procedure)

def insert_order_item(food_item, quantity, order_id):
    cnx = get_db_connection()
    cursor = cnx.cursor()

    try:
        cursor.callproc("insert_order_item", (food_item, quantity, order_id))
        cnx.commit()
        return 1
    except:
        cnx.rollback()
        return -1
    finally:
        cursor.close()
        cnx.close()



# Insert Order Tracking

def insert_order_tracking(order_id, status):
    cnx = get_db_connection()
    cursor = cnx.cursor()

    query = "INSERT INTO order_tracking (order_id, status) VALUES (%s, %s)"
    cursor.execute(query, (order_id, status))
    cnx.commit()

    cursor.close()
    cnx.close()



# Get total order price

def get_total_order_price(order_id):
    cnx = get_db_connection()
    cursor = cnx.cursor()

    cursor.execute("SELECT get_total_order_price(%s)", (order_id,))
    result = cursor.fetchone()[0]

    cursor.close()
    cnx.close()

    return result
