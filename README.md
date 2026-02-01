# Food Ordering Chatbot 🤖🍔

A chatbot built using **Dialogflow ES** with a **Python backend webhook** and **MySQL**

---

## Features
- Start a new food order
- Add items to order
- Remove items
- Complete order
- Track order status

---

## Tech Stack
- Dialogflow ES
- Python
- FastAPI
- Uvicorn
- Ngrok (for local testing)

---

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt

Start the backend server

uvicorn main:app --reload

Expose the local server using ngrok

ngrok http 8000

