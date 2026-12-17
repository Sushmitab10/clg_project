
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Skill Project Recommendation Platform"
)

class Student(BaseModel):
    name: str
    skills: List[str]
    interests: List[str]
    difficulty: str

@app.get("/")
def home():
    return {
        "message": "Welcome to Skill Project Recommendation Platform API"
    }

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student information received successfully",
        "student_details": student
    }
