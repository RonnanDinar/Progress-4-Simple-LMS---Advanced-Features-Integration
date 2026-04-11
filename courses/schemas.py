from ninja import Schema, ModelSchema
from typing import List, Optional
from datetime import datetime
from .models import User, Course, Lesson

# Schema untuk Output User (Tanpa Password!)
class UserOut(Schema):
    id: int
    username: str
    email: str
    role: str

# Schema untuk Input Registrasi
class RegisterIn(Schema):
    username: str
    email: str
    password: str
    role: str = "student"

# Schema untuk Input Course (Instructor Only)
class CourseIn(Schema):
    title: str
    description: str
    category_id: int

# Schema untuk Output Course
class CourseOut(Schema):
    id: int
    title: str
    description: str
    instructor: UserOut
    created_at: datetime