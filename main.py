from fastapi import FastAPI
from pydantic import BaseModel
import os
import openai

app = FastAPI()

openai.api_key = os.getenv("OPENAI_API_KEY")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "AI core online"}

@app.post("/chat")
def chat(req: ChatRequest):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": "You are a reliable AI assistant. Answer clearly, honestly, and never hallucinate."
            },
            {
                "role": "user",
                "content": req.message
            }
        ],
        temperature=0.2
    )
    return {"reply": response.choices[0].message.content}
