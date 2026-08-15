from django.contrib import admin
from .models import Notice, Assignment, AssignmentSubmission

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_posted', 'visible_to_students', 'visible_to_teachers')
    list_filter = ('visible_to_students', 'visible_to_teachers', 'date_posted')
    search_fields = ('title',)

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'section', 'teacher', 'due_date')
    list_filter = ('subject', 'section', 'teacher')

@admin.register(AssignmentSubmission)
class AssignmentSubmissionAdmin(admin.ModelAdmin):
    list_display = ('assignment', 'student', 'submitted_at', 'marks_awarded')
    list_filter = ('assignment', 'student')