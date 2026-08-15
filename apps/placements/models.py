from django.db import models
from django.utils import timezone

class JobPosting(models.Model):
    company_name = models.CharField(max_length=200)
    job_role = models.CharField(max_length=100)
    description = models.TextField()
    salary_package = models.CharField(max_length=50, help_text="e.g., 6.5 LPA or 15k/month Stipend")
    location = models.CharField(max_length=100)
    eligibility_criteria = models.CharField(max_length=200, help_text="e.g., B.Tech CSE, Minimum 7.0 CGPA", blank=True, null=True)
    application_deadline = models.DateField()
    is_active = models.BooleanField(default=True, help_text="Uncheck to hide this job from students")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.company_name} - {self.job_role}"

class PlacementApplication(models.Model):
    STATUS_CHOICES = (
        ('APPLIED', 'Applied'),
        ('SHORTLISTED', 'Shortlisted for Interview'),
        ('SELECTED', 'Selected / Placed'),
        ('REJECTED', 'Rejected'),
    )

    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE, related_name='applications')
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE, related_name='job_applications')
    resume = models.FileField(upload_to='placements/resumes/', help_text="Upload PDF format only")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='APPLIED')
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # A student can only apply to a specific job posting once
        unique_together = ('job', 'student')
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.student.user.username} applied to {self.job.company_name}"