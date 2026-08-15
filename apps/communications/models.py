from django.db import models
from django.utils import timezone

class Notice(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)
    file_attachment = models.FileField(upload_to='notices/', blank=True, null=True)
    
    # Permissions
    visible_to_students = models.BooleanField(default=True)
    visible_to_teachers = models.BooleanField(default=True)

    class Meta:
        ordering = ['-date_posted']

    def __str__(self):
        return self.title

class Assignment(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    subject = models.ForeignKey('core.Subject', on_delete=models.CASCADE)
    section = models.ForeignKey('core.Section', on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.TeacherProfile', on_delete=models.CASCADE)
    due_date = models.DateTimeField()
    assignment_file = models.FileField(upload_to='assignments/questions/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.subject.code}"

class AssignmentSubmission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE)
    submission_file = models.FileField(upload_to='assignments/submissions/')
    submitted_at = models.DateTimeField(auto_now_add=True)
    marks_awarded = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    teacher_feedback = models.TextField(blank=True, null=True)

    class Meta:
        # A student can only submit one final file per assignment
        unique_together = ('assignment', 'student')

    def __str__(self):
        return f"{self.student.user.username} - {self.assignment.title}"