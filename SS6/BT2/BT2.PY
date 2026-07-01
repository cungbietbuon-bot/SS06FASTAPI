from fastapi import FastAPI, HTTPException
from models.student_request import StudentRequest
app = FastAPI()
students = [
    {
        "id": 1,
        "code": "SV001",
        "name": "Nguyen Van A",
        "email": "a@gmail.com",
        "age": 20
    },
    {
        "id": 2,
        "code": "SV002",
        "name": "Tran Thi B",
        "email": "b@gmail.com",
        "age": 22
    },
    {
        "id": 3,
        "code": "SV003",
        "name": "Le Van C",
        "email": "c@gmail.com",
        "age": 18
    }
]

@app.post("/students")
def create_student(request: StudentRequest):

    new_student = {
        "id": len(students) + 1,
        "code": request.code,
        "name": request.name,
        "email": request.email,
        "age": request.age
    }

    students.append(new_student)

    return new_student

@app.get("/students")
def get_students(
    keyword: str = None,
    min_age: int = None,
    max_age: int = None
):

    result = []

    for student in students:

        if keyword != None:
            if keyword.lower() not in student["name"].lower() and \
               keyword.lower() not in student["code"].lower() and \
               keyword.lower() not in student["email"].lower():
                continue

        if min_age != None:
            if student["age"] < min_age:
                continue

        if max_age != None:
            if student["age"] > max_age:
                continue

        result.append(student)

    return result

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, request: StudentRequest):

    for student in students:

        if student["id"] == student_id:

            student["code"] = request.code
            student["name"] = request.name
            student["email"] = request.email
            student["age"] = request.age

            return student

    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:
            students.remove(student)
            return {
                "message": "Delete successfully"
            }

    raise HTTPException(status_code=404, detail="Student not found")