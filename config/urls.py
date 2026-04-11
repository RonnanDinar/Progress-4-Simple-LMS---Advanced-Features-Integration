from django.contrib import admin
from django.urls import path
from courses.api import api  # Import dari file api.py kamu

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls),  # Jalur utama API kamu
]