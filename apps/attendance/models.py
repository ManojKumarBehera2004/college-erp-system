from django.db import models
from datetime import date

class AttendanceSession(models.Model):
    TIME_SLOTS = (
        ('09-10', '09:00 AM - 10:00 AM'),
        ('10-11', '10:00 AM - 11:00 AM'),
        ('11-12', '11:00 AM - 12:00 PM'),
        ('12-01', '12:00 PM - 01:00 PM'),
        # 01:00 PM - 02:00 PM is Lunch Break (Excluded)
        ('02-03', '02:00 PM - 03:00 PM'),
        ('03-04', '03:00 PM - 04:00 PM'),
    )

    date = models.DateField(default=date.today)
    time_slot = models.CharField(max_length=10, choices=TIME_SLOTS, default='09-10')
    subject = models.ForeignKey('core.Subject', on_delete=models.CASCADE)
    section = models.ForeignKey('core.Section', on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.TeacherProfile', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # A teacher cannot take attendance for the same subject, section, on the same date, AT THE SAME TIME.
        unique_together = ('date', 'time_slot', 'subject', 'section')
        
    def __str__(self):
        return f"{self.subject.code} - {self.section} ({self.date} | {self.get_time_slot_display()})"

class AttendanceRecord(models.Model):
    STATUS_CHOICES = (
        ('PRESENT', 'Present'),
        ('ABSENT', 'Absent'),
        ('LATE', 'Late'),
    )
    
    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE, related_name='records')
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PRESENT')

    class Meta:
        unique_together = ('session', 'student')
        
    def __str__(self):
        return f"{self.student.user.username} - {self.status}"