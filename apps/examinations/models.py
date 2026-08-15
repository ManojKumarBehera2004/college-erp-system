from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Exam(models.Model):
    EXAM_TYPES = (
        ('INTERNAL', 'Internal Assessment'),
        ('MID_TERM', 'Mid-Term Examination'),
        ('FINAL', 'Final Semester Examination'),
    )
    
    name = models.CharField(max_length=200)
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPES)
    academic_year = models.CharField(max_length=9, help_text="e.g., 2025-2026")
    start_date = models.DateField()
    end_date = models.DateField()
    is_published = models.BooleanField(default=False, help_text="Check to make results visible to students")
    
    def __str__(self):
        return f"{self.name} ({self.academic_year})"

class Marks(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='marks')
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey('core.Subject', on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.TeacherProfile', on_delete=models.SET_NULL, null=True)
    
    # Marks entry
    internal_marks = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(40)])
    external_marks = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(60)])
    
    # Auto-calculated fields
    total_marks = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    grade = models.CharField(max_length=2, blank=True, null=True)
    is_pass = models.BooleanField(default=False)

    class Meta:
        unique_together = ('exam', 'student', 'subject')
        verbose_name_plural = "Marks"

    def save(self, *args, **kwargs):
        # Auto-calculate total marks
        self.total_marks = self.internal_marks + self.external_marks
        
        # Auto-calculate grade based on standard 100-point scale
        if self.total_marks >= 90:
            self.grade = 'O'  # Outstanding
        elif self.total_marks >= 80:
            self.grade = 'E'  # Excellent
        elif self.total_marks >= 70:
            self.grade = 'A'
        elif self.total_marks >= 60:
            self.grade = 'B'
        elif self.total_marks >= 50:
            self.grade = 'C'
        elif self.total_marks >= 40:
            self.grade = 'D'
        else:
            self.grade = 'F'  # Fail
            
        # Determine Pass/Fail (Must score at least 40 overall, and at least 20 in external)
        self.is_pass = (self.total_marks >= 40) and (self.external_marks >= 20)
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.user.username} - {self.subject.code} - {self.total_marks}"