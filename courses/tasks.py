# courses/tasks.py
from celery import shared_task
import time

@shared_task
def send_enrollment_email(user_email, course_title):
    print(f"Mengirim email ke {user_email} untuk pendaftaran kursus: {course_title}...")
    time.sleep(2) # Simulasi delay pengiriman email
    return f"Email sent to {user_email}"

@shared_task
def generate_certificate(user_id, course_title):
    print(f"Membuat sertifikat untuk user {user_id} di kursus {course_title}...")
    time.sleep(5) # Simulasi pembuatan PDF
    return f"Certificate ready for {user_id}"

@shared_task
def update_course_statistics():
    print("Memperbarui statistik jumlah pendaftar kursus (Cronjob/Beat)...")
    return "Statistics updated"

@shared_task
def export_course_report(course_id):
    print(f"Mengekspor laporan CSV untuk kursus {course_id} secara background...")
    time.sleep(4)
    return "Exported CSV"