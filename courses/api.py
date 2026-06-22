from ninja_extra import NinjaExtraAPI
from ninja_extra.throttling import UserRateThrottle
from ninja_jwt.controller import NinjaJWTDefaultController
from ninja_jwt.authentication import JWTAuth
from ninja.errors import HttpError
from django.contrib.auth.hashers import make_password
from django.core.cache import cache
from typing import List

from .models import User, Course
from .schemas import UserOut, RegisterIn, CourseIn, CourseOut
from .mongo_utils import log_user_activity
from .tasks import send_enrollment_email

# Inisialisasi Rate Limiter (60 requests/minute)
burst_throttle = UserRateThrottle('60/m')

# Inisialisasi API TANPA throttle_classes di sini
api = NinjaExtraAPI(title="Simple LMS API", version="1.0.0")
api.register_controllers(NinjaJWTDefaultController)

@api.post("/auth/register", response={201: UserOut}, tags=["Auth"], throttle=burst_throttle)
def register(request, data: RegisterIn):
    if User.objects.filter(username=data.username).exists():
        raise HttpError(400, "Username sudah digunakan")
    
    user = User.objects.create(
        username=data.username,
        email=data.email,
        password=make_password(data.password),
        role=data.role
    )
    log_user_activity(user.id, user.username, "REGISTER", "/auth/register")
    return 201, user

@api.get("/auth/me", auth=JWTAuth(), response=UserOut, tags=["Auth"], throttle=burst_throttle)
def get_me(request):
    log_user_activity(request.auth.id, request.auth.username, "GET_PROFILE", "/auth/me")
    return request.auth

@api.get("/courses", response=List[CourseOut], tags=["Courses"], throttle=burst_throttle)
def list_courses(request):
    cache_key = "all_courses_list"
    courses = cache.get(cache_key)
    
    if not courses:
        courses = list(Course.objects.select_related('instructor').all())
        cache.set(cache_key, courses, timeout=60 * 15)
    
    return courses

@api.post("/courses", auth=JWTAuth(), response={201: CourseOut}, tags=["Courses"], throttle=burst_throttle)
def create_course(request, data: CourseIn):
    if request.auth.role != 'instructor':
        raise HttpError(403, "Hanya Instructor yang diizinkan!")
    
    course = Course.objects.create(
        title=data.title,
        description=data.description,
        category_id=data.category_id,
        instructor=request.auth
    )
    
    # Hapus cache
    cache.delete("all_courses_list")
    log_user_activity(request.auth.id, request.auth.username, "CREATE_COURSE", "/courses")
    
    return 201, course

@api.post("/courses/{course_id}/enroll", auth=JWTAuth(), tags=["Courses"], throttle=burst_throttle)
def enroll_course(request, course_id: int):
    course = Course.objects.get(id=course_id)
    # Memanggil Celery task secara Asynchronous
    send_enrollment_email.delay(request.auth.email, course.title)
    return {"message": "Berhasil daftar. Email konfirmasi sedang dikirim."}