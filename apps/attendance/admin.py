from django.contrib import admin
from .models import AttendanceSession, AttendanceRecord

class AttendanceRecordInline(admin.TabularInline):
    model = AttendanceRecord
    extra = 0

@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display = ('date', 'time_slot', 'subject', 'section', 'teacher') # Added time_slot here
    list_filter = ('date', 'time_slot', 'subject', 'section') # Added time_slot here
    inlines = [AttendanceRecordInline]

@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ('session', 'student', 'status')
    list_filter = ('status', 'session__date')
    search_fields = ('student__user__username', 'session__subject__name')