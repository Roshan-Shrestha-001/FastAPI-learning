from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

class User(BaseModel):
    user_id: int
    age: int
@app.post("/users")
def create_user(user: User):
    if user.age < 0:
        raise HTTPException(status_code=400, detail="Age cannot be negative")
    return {
        "data": user
    } 