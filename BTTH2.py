from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class Student(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)

@app.post("/students")
def add_student(student: Student):
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(status_code=400, detail="Code already exists")
        
    new_id = len(students) + 1
    new_student = {
        "id": new_id,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }
    students.append(new_student)
    return {
        "message": "Add student successfully",
        "data": new_student
    }

@app.get("/students")
def get_students(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"]
            or keyword in s["code"]
            or keyword in s["email"]
        ]
    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]
    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return result


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    for s in students:
        if s["code"] == student.code and s["id"] != student_id:
            raise HTTPException(status_code=400, detail="Code already exists")
    for s in students:
        if s["id"] == student_id:
            s["code"] = student.code
            s["name"] = student.name
            s["email"] = student.email
            s["age"] = student.age

            return {
                "message": "Update successfully",
                "data": s
            }

    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Delete successfully"}

    raise HTTPException(status_code=404, detail="Student not found")
