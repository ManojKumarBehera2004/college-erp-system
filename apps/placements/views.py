from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.accounts.decorators import role_required
from .models import JobPosting, PlacementApplication
from datetime import date

@login_required
@role_required(['STUDENT'])
def student_placements(request):
    """View for students to see active job postings and apply."""
    student = request.user.student_profile
    today = date.today()
    
    # Get active jobs where the deadline hasn't passed
    active_jobs = JobPosting.objects.filter(is_active=True, application_deadline__gte=today)
    
    # Get jobs the student has already applied to (so we can show their status)
    my_applications = PlacementApplication.objects.filter(student=student)
    applied_job_ids = list(my_applications.values_list('job_id', flat=True))

    if request.method == 'POST':
        job_id = request.POST.get('job_id')
        job = get_object_or_404(JobPosting, id=job_id)
        
        if 'resume' in request.FILES:
            PlacementApplication.objects.create(
                job=job,
                student=student,
                resume=request.FILES['resume']
            )
            messages.success(request, f"Successfully applied for the {job.job_role} position at {job.company_name}!")
            return redirect('student_placements')

    return render(request, 'placements/student_placements.html', {
        'active_jobs': active_jobs,
        'my_applications': my_applications,
        'applied_job_ids': applied_job_ids
    })