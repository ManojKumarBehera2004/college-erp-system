from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    
    def __str__(self):
        return f"{self.name} ({self.code})"

class Course(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.name} - {self.department.code}"

class Batch(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='batches')
    start_year = models.IntegerField()
    end_year = models.IntegerField()
    
    def __str__(self):
        return f"{self.course.code} ({self.start_year}-{self.end_year})"

class Semester(models.Model):
    number = models.IntegerField(unique=True)
    
    def __str__(self):
        return f"Semester {self.number}"

class Section(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    name = models.CharField(max_length=10)
    
    class Meta:
        unique_together = ('department', 'semester', 'name')
        
    def __str__(self):
        return f"{self.department.code} - Sem {self.semester.number} - Sec {self.name}"

class Subject(models.Model):
    SUBJECT_TYPES = (
        ('THEORY', 'Theory'),
        ('LAB', 'Practical / Lab'),
    )
    
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    is_elective = models.BooleanField(default=False)
    
    # NEW FIELD: Tell the system if this is a theory or lab class
    subject_type = models.CharField(max_length=10, choices=SUBJECT_TYPES, default='THEORY')

    def __str__(self):
        return f"{self.code} - {self.name}"

class DaysOfWeek(models.TextChoices):
    MONDAY = 'MON', 'Monday'
    TUESDAY = 'TUE', 'Tuesday'
    WEDNESDAY = 'WED', 'Wednesday'
    THURSDAY = 'THU', 'Thursday'
    FRIDAY = 'FRI', 'Friday'
    SATURDAY = 'SAT', 'Saturday'

class ClassTimetable(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='timetables')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.TeacherProfile', on_delete=models.CASCADE)
    day = models.CharField(max_length=3, choices=DaysOfWeek.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room_number = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        ordering = ['day', 'start_time']
        
    def __str__(self):
        return f"{self.section} - {self.subject.code} ({self.day})"