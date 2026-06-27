from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Hệ thống quản lý sinh viên")

# Giả định danh sách sinh viên hiện có trong hệ thống
students_database = [
    {"id": 1, "name": "Nguyen Van A", "age": 20},
    {"id": 2, "name": "Tran Thi B", "age": 21},
    {"id": 3, "name": "Le Van C", "age": 22}
]

# ĐÃ SỬA: Đường dẫn đúng dạng số nhiều, HTTP method GET phù hợp
@app.get("/students", tags=["Sinh Viên"], summary="Lấy toàn bộ danh sách sinh viên")
def get_all_students():
    """
    API trả về toàn bộ danh sách sinh viên trong hệ thống
    Đáp ứng đúng yêu cầu nghiệp vụ và sửa lỗi trả về 1 phần tử.
    """
    # ĐÃ SỬA: Trả về toàn bộ danh sách database thay vì chỉ students[0]
    return students_database