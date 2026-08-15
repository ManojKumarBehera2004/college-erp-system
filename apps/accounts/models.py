from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('SUPER_ADMIN', 'Super Admin'),
        ('ADMIN', 'College Admin'),
        ('TEACHER', 'Teacher'),
        ('STUDENT', 'Student'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='STUDENT')
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"


class StudentProfile(models.fields.related.OneToOneField):
    pass # We will use a standard OneToOneField below

# Keep your existing imports and Custom User model exactly as they are at the top of the file...

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    roll_number = models.CharField(max_length=20, unique=True, blank=True, null=True)
    registration_number = models.CharField(max_length=50, unique=True, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=(('M', 'Male'), ('F', 'Female'), ('O', 'Other')), blank=True)
    address = models.TextField(blank=True, null=True)
    
    # New Academic Relations
    department = models.ForeignKey('core.Department', on_delete=models.SET_NULL, null=True, blank=True)
    course = models.ForeignKey('core.Course', on_delete=models.SET_NULL, null=True, blank=True)
    batch = models.ForeignKey('core.Batch', on_delete=models.SET_NULL, null=True, blank=True)
    current_semester = models.ForeignKey('core.Semester', on_delete=models.SET_NULL, null=True, blank=True)
    section = models.ForeignKey('core.Section', on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"Student: {self.user.username}"


class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    employee_id = models.CharField(max_length=50, unique=True, blank=True, null=True)
    designation = models.CharField(max_length=100, blank=True, null=True)
    qualification = models.CharField(max_length=200, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=(('M', 'Male'), ('F', 'Female'), ('O', 'Other')), blank=True)
    address = models.TextField(blank=True, null=True)
    
    # New Academic Relations
    department = models.ForeignKey('core.Department', on_delete=models.SET_NULL, null=True, blank=True)
    subjects = models.ManyToManyField('core.Subject', blank=True, related_name='teachers')

    def __str__(self):
        return f"Teacher: {self.user.username}"