from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

class Person(BaseModel):
    id: int
    name: str
    age: int

DB: List[Person] = [
    Person(id=1,name="Jamila", age=22),
    Person(id=2,name="Alex", age=18),
    Person(id=3,name="Ali", age=15)
]

@app.get("/api01")
def api01():
    return DB

@app.get("/api02")
def api02():
    with open("./date.json", "r") as file:
        date = json.load(file)
    return date

