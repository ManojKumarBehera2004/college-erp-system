from django.contrib import admin
from .models import JobPosting, PlacementApplication

class PlacementApplicationInline(admin.TabularInline):
    model = PlacementApplication
    extra = 0
    readonly_fields = ('student', 'resume', 'applied_at')
    # Admins only need to change the status, they shouldn't edit the student's resume
    fields = ('student', 'resume', 'status', 'applied_at')

@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'job_role', 'salary_package', 'application_deadline', 'is_active')
    list_filter = ('is_active', 'application_deadline')
    search_fields = ('company_name', 'job_role')
    inlines = [PlacementApplicationInline]

@admin.register(PlacementApplication)
class PlacementApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'job', 'status', 'applied_at')
    list_filter = ('status', 'job__company_name')
    search_fields = ('student__user__username', 'job__company_name')