def extract_session_id(session_str: str):
    import re
    context_name = "projects/base-chatbot-for-food-del-fcvb/agent/sessions/2ae303f0-7d29-c4ee-f1f1-bfbe13942eb1/contexts/ongoing-order"

    match = re.search(r"/sessions/([^/]+)", session_str)

    if match:
        session_id = match.group(1)
        return session_id
    return ""



def get_str_from_food_dict(food_dict: dict):
    return ", ".join([f"{qty} {item}" for item, qty in food_dict.items()])

if __name__=="__main__":
    print(get_str_from_food_dict({"samosa": 2, "chhole": 5}))

