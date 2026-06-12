from fastapi import FastAPI, depends

app = FastAPI()

def common_logic():
    return "Hello, World!"
    
@app.get("/home")

def home( data = depends(common_logic)):
    return {"message": data}