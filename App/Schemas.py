from pydantic import BaseModel, EmailStr
from typing import Optional, List


class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class AttendanceLogCreate(BaseModel):
    student_id: int
    course_id: int
    present: bool
    submitted_by: Optional[int]

class AttendanceLogUpdate(BaseModel):
    student_id: Optional[int]
    course_id: Optional[int]
    present: Optional[bool]

class StudentCreate(BaseModel):
    full_name: str
    department_id: int
    class_name: str
    submitted_by: Optional[int]

class StudentUpdate(BaseModel):
    full_name: Optional[str]
    department_id: Optional[int]
    class_name: Optional[str]

class DepartmentCreate(BaseModel):
    department_name: str
    submitted_by: Optional[int]

class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = None
    submitted_by: Optional[int] = None

class CourseCreate(BaseModel):
    course_name: str
    department_id: int
    semester: str
    class_name: str
    lecture_hours: int
    submitted_by: Optional[int]


class CourseUpdate(BaseModel):
    course_name: Optional[str]
    department_id: Optional[int]
    semester: Optional[str]
    class_name: Optional[str]
    lecture_hours: Optional[int]


class UserCreate(BaseModel):
    type: str
    full_name: str
    username: str
    email: EmailStr
    password: str
    submitted_by: Optional[int] = None

class UserUpdate(BaseModel):
    type: Optional[str]
    full_name: Optional[str]
    username: Optional[str]
    email: Optional[EmailStr]
    password: Optional[str]
