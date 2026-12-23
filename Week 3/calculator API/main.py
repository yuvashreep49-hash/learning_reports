from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Numbers(BaseModel):
    num1: float
    num2: float


@app.post("/add")
def addition(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"operation": "Addition", "result": result}


@app.post("/subtract")
def subtraction(numbers: Numbers):
    result = numbers.num1 - numbers.num2
    return {"operation": "Subtraction", "result": result}


@app.post("/multiply")
def multiplication(numbers: Numbers):
    result = numbers.num1 * numbers.num2
    return {"operation": "Multiplication", "result": result}


@app.post("/divide")
def division(numbers: Numbers):
    if numbers.num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    result = numbers.num1 / numbers.num2
    return {"operation": "Division", "result": result}


@app.get("/")
def home():
    return {"message": "Welcome to Calculator API"}
