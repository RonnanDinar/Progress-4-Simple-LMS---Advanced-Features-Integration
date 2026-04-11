from ninja_extra import NinjaExtraAPI
from ninja_jwt.controller import NinjaJWTDefaultController
from ninja_jwt.authentication import JWTAuth
from ninja.errors import HttpError
from django.contrib.auth.hashers import make_password
from typing import List
from .models import User, Course
from .schemas import UserOut, RegisterIn, CourseIn, CourseOut

# Inisialisasi API
api = NinjaExtraAPI(title="Simple LMS API", version="1.0.0")

# 1. Menambahkan endpoint Login (Token Pair)
api.register_controllers(NinjaJWTDefaultController)

# ==================== AUTH ENDPOINTS ====================

@api.post("/auth/register", response={201: UserOut}, tags=["Auth"])
def register(request, data: RegisterIn):
    if User.objects.filter(username=data.username).exists():
        raise HttpError(400, "Username sudah digunakan")
    
    user = User.objects.create(
        username=data.username,
        email=data.email,
        password=make_password(data.password),
        role=data.role
    )
    return 201, user

@api.get("/auth/me", auth=JWTAuth(), response=UserOut, tags=["Auth"])
def get_me(request):
    # request.auth di sini berisi objek User yang login
    return request.auth

# ==================== COURSE ENDPOINTS ====================

@api.get("/courses", response=List[CourseOut], tags=["Courses"])
def list_courses(request):
    return Course.objects.select_related('instructor').all()

@api.post("/courses", auth=JWTAuth(), response={201: CourseOut}, tags=["Courses"])
def create_course(request, data: CourseIn):
    # Pengecekan Role (RBAC)
    if request.auth.role != 'instructor':
        raise HttpError(403, "Hanya Instructor yang diizinkan!")
    
    course = Course.objects.create(
        title=data.title,
        description=data.description,
        category_id=data.category_id,
        instructor=request.auth
    )
    return 201, course