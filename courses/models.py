from django.db import models
from django.contrib.auth.models import AbstractUser

# ==========================================
# 1. Custom User Model (Role: Admin, Instructor, Student)
# ==========================================
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('instructor', 'Instructor'),
        ('student', 'Student'),
    )
    role = models.CharField(
        max_length=15, 
        choices=ROLE_CHOICES, 
        default='student'
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


# ==========================================
# 2. Category (Self-referencing untuk Hierarchy)
# ==========================================
class Category(models.Model):
    name = models.CharField(max_length=100)
    # parent 'self' memungkinkan kategori memiliki sub-kategori
    parent = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='subcategories'
    )

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


# ==========================================
# 3. Model Managers & QuerySet (Optimization Kriteria 25%)
# ==========================================
class CourseQuerySet(models.QuerySet):
    def for_listing(self):
        """Optimasi N+1 dengan select_related dan hitung jumlah lesson dengan annotate"""
        return self.select_related('instructor', 'category').annotate(
            lesson_count=models.Count('lessons')
        )

class EnrollmentQuerySet(models.QuerySet):
    def for_student_dashboard(self, student):
        """Optimasi untuk dashboard menggunakan prefetch_related"""
        return self.filter(student=student).select_related('course').prefetch_related('course__lessons')


# ==========================================
# 4. Course Model
# ==========================================
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    instructor = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'instructor'},
        related_name='taught_courses'
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='courses'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    objects = CourseQuerySet.as_manager()

    def __str__(self):
        return self.title


# ==========================================
# 5. Lesson Model (Ordering)
# ==========================================
class Lesson(models.Model):
    course = models.ForeignKey(
        Course, 
        on_delete=models.CASCADE, 
        related_name='lessons'
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order'] # Menjamin urutan tampil selalu berdasarkan field 'order'

    def __str__(self):
        return f"{self.course.title} - {self.title}"


# ==========================================
# 6. Enrollment Model (Unique Constraint)
# ==========================================
class Enrollment(models.Model):
    student = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'student'}
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    objects = EnrollmentQuerySet.as_manager()

    class Meta:
        # Menjamin satu mahasiswa hanya bisa daftar satu course sekali
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.username} -> {self.course.title}"


# ==========================================
# 7. Progress Model (Tracking Lesson Completion)
# ==========================================
class Progress(models.Model):
    enrollment = models.ForeignKey(
        Enrollment, 
        on_delete=models.CASCADE, 
        related_name='lesson_progress'
    )
    lesson = models.ForeignKey