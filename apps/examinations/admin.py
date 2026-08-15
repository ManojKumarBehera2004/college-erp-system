from django.contrib import admin
from .models import Exam, Marks

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('name', 'exam_type', 'academic_year', 'start_date', 'is_published')
    list_filter = ('exam_type', 'academic_year', 'is_published')
    search_fields = ('name',)

@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'subject', 'total_marks', 'grade', 'is_pass')
    list_filter = ('exam', 'subject', 'is_pass', 'grade')
    search_fields = ('student__user__username', 'subject__name')
    readonly_fields = ('total_marks', 'grade', 'is_pass') # Prevent manual editing of calculated fields