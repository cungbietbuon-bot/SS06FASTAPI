from fastapi import FastAPI
from pydantic import BaseModel
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

app = FastAPI()

@app.get("/courses",tags=["Courses"])
def get_courses():
    return {
        "status": "success",
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }        

@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "success",
                "message": "Lấy khoá học thành công",
                "data": course
            }
            
class CourseCreated(BaseModel):
    code: str
    name: str
    duration: int
    fee: int

@app.post("/courses",tags=["Courses"])
def create_courses(course_receive: CourseCreated):
    new_course = {
        "id":len(courses) +1,
        "code": course_receive.code,
        "name": course_receive.name,
        "duration": course_receive.duration,
        "fee": course_receive.fee
    }    


class CourseRequest(BaseModel):
    code: str
    name: str 
    duration: int
    fee: int 
    
@app.put("/courses/{course_id}", tags=["Courses"])
def update_course(course_id: int, course_receive: CourseRequest):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            courses[index].update(course_receive)
            return {
                "status": "success",
                "message": "Cập nhật khoá học thành công"
            }    

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for course in courses:

        if course["id"] == course_id:
            courses.remove(course)

            return {
                "status": "success",
                "message": "Xóa thành công"
            }

    return {
        "status": "error",
        "message": "Course not found"
    }        