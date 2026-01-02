from fastapi import FastAPI
import os
from dotenv import load_dotenv
import uvicorn

from models import TicketCreate, Ticket
from services import AIService

load_dotenv()

aiservice = AIService()
tickets_db = []

app = FastAPI(title="AI App")

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Server is running successfully 🚀"}


@app.get("/health")
def health():
    return {"msg": "Backend is running"}


@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    ticket_id = len(tickets_db) + 1

    prompt = f"""
    You are a support agent. Given a problem by a user, you should answer it
    politely, clearly, and concisely.

    User query:
    Title: {ticket.title}
    Description: {ticket.description}
    """

    response = aiservice.generate_reply(prompt)

    new_ticket = Ticket(
        id=ticket_id,
        title=ticket.title,
        description=ticket.description,
        ai_reply=response,
    )

    tickets_db.append(new_ticket)

    return {
        "msg": "Ticket created successfully",
        "ticket": new_ticket
    }


@app.get("/tickets")
def get_tickets():
    return tickets_db

# 🔥 Uvicorn entry point
if __name__ == "__main__":
    uvicorn.run(
        "main:app",   # change `main` if your file name is different
        host="127.0.0.1",
        port=8000,
        reload=True
    )



# PS C:\Users\samrudhi\Desktop\proj> & C:/Python314/python.exe c:/Users/samrudhi/Desktop/proj/main.py
#  run krnyasathi
# PS C:\Users\samrudhi\Desktop\proj> py -3.11 -m pip install fastapi uvicorn python-dotenv
# 3.11 madhe uvicorn install krnyasathi