
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/users")
def get_users():
    return {"users": ["John", "Alex", "David"]}

@app.post("/users")
def create_user():
    return {"message": "User created"}
