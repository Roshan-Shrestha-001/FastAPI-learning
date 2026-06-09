from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def read_user(user_id: int= 10):
    return {"user_id": user_id}