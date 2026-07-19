from fastapi import FastAPI
from ollama import Client
from pydantic import BaseModel

# Connect to your Ollama server running in Docker
client = Client(
    host = "http://localhost:11434/" # if model is deployed at server then use that url for this.
)

class ChatMessage(BaseModel):
    message : str


app = FastAPI()

@app.post("/chat")
def chat(request : ChatMessage):
    response = client.chat(
        model = "smollm2:135m",
        messages = [
            { "role" : "user" , "message" : request.message}
        ],
    )
    print(f"{response}")
    return {"response" : response["message"]["content"]}

