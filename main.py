
from fastapi import FastAPI, Request
import os, httpx
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

@app.post("/generate")
async def generate(request: Request):
    data = await request.json()
    prompt = data.get("prompt")

    headers = {
        "Authorization": f"Bearer {os.getenv('GEMINI_KEY')}",
        "Content-Type": "application/json"
    }
    body = { "contents": [{ "parts": [{ "text": prompt }] }] }
    async with httpx.AsyncClient() as client:
        response = await client.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent", headers=headers, json=body)

    return response.json()
