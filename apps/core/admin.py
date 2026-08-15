from django.contrib import admin
from .models import Department, Course, Batch, Semester, Section, Subject

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'department')
    list_filter = ('department',)

@admin.register(Batch)
class BatchAdmin(admin.ModelAdmin):
    list_display = ('course', 'start_year', 'end_year')
    list_filter = ('course', 'start_year')

@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('number',)

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'semester')
    list_filter = ('department', 'semester')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'department', 'semester', 'subject_type')
    list_filter = ('department', 'semester', 'subject_type')
    search_fields = ('name', 'code')

from .models import Department, Course, Batch, Semester, Section, Subject, ClassTimetable

# ... keep existing admin registrations ...

@admin.register(ClassTimetable)
class ClassTimetableAdmin(admin.ModelAdmin):
    list_display = ('section', 'subject', 'teacher', 'day', 'start_time', 'end_time', 'room_number')
    list_filter = ('day', 'section', 'teacher')