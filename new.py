from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hi! I am your personal assistant. "}
    
@app.get("/about")
def about():
    return {"message": "I am a chatbot designed to assist you with various tasks and provide information. I can help you with scheduling, answering questions, and much more. Feel free to ask me anything!"}