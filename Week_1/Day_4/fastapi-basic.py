from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"hello": "world"}

@app.get("/greet/{name}")
def greet(name:str):
    greeting = f"Welcome {name}"
    return {"message": greeting}