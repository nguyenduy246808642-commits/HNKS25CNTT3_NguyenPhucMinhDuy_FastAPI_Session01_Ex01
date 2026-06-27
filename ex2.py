from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/student")
def get_student():
   return students[0]

# Endpoint là: /student
# Gọi GET/students lỗi là do đường dẫn không khớp với endpoint 
# endpoint /student chưa phù hợp vì đnag là số ít
# endpoit chuẩn sẽ là GET /students 
# return students[0] sẽ chỉ trả về học sinh đầu tiên chứ không trả về toàn bộ

# sửa
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_student():
   return students
