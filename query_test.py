import os
import django
from django.db import connection, reset_queries

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from courses.models import Course

def run_test():
    # 1. Tanpa Optimasi (N+1 Problem)
    reset_queries()
    print("=== MENGAMBIL DATA TANPA OPTIMASI ===")
    courses = Course.objects.all()
    for c in courses:
        # Ini akan memicu query tambahan ke DB setiap kali akses instructor
        print(f"Course: {c.title} | Instructor: {c.instructor.username}")
    print(f"Jumlah Query: {len(connection.queries)}")

    # 2. Dengan Optimasi (select_related)
    reset_queries()
    print("\n=== MENGAMBIL DATA DENGAN OPTIMASI ===")
    courses_optimized = Course.objects.for_listing()
    for c in courses_optimized:
        # Ini hanya 1 query karena sudah di-JOIN di awal
        print(f"Course: {c.title} | Instructor: {c.instructor.username}")
    print(f"Jumlah Query: {len(connection.queries)}")

if __name__ == "__main__":
    run_test()