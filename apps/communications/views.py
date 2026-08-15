from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.accounts.decorators import role_required
from apps.core.models import Subject, Section
from .models import Notice, Assignment, AssignmentSubmission

@login_required
def notice_board(request):
    """Global Notice Board tailored to the user's role."""
    role = request.user.role
    if role == 'STUDENT':
        notices = Notice.objects.filter(visible_to_students=True)
    elif role == 'TEACHER':
        notices = Notice.objects.filter(visible_to_teachers=True)
    else:
        notices = Notice.objects.all()
        
    return render(request, 'communications/notice_board.html', {'notices': notices})

@login_required
@role_required(['TEACHER'])
def teacher_assignments(request):
    """Teacher view to see and create assignments."""
    teacher = request.user.teacher_profile
    assignments = Assignment.objects.filter(teacher=teacher)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        subject_id = request.POST.get('subject_id')
        section_id = request.POST.get('section_id')
        due_date = request.POST.get('due_date')
        file = request.FILES.get('assignment_file')
        
        subject = get_object_or_404(Subject, id=subject_id)
        section = get_object_or_404(Section, id=section_id)
        
        Assignment.objects.create(
            title=title, description=description, subject=subject,
            section=section, teacher=teacher, due_date=due_date,
            assignment_file=file
        )
        messages.success(request, "Assignment published to students!")
        return redirect('teacher_assignments')

    subjects = teacher.subjects.all()
    sections = Section.objects.all()
    return render(request, 'communications/teacher_assignments.html', {
        'assignments': assignments, 'subjects': subjects, 'sections': sections
    })

@login_required
@role_required(['STUDENT'])
def student_assignments(request):
    """Student view to see assignments and upload submissions."""
    student = request.user.student_profile
    # Only show assignments for the student's section
    assignments = Assignment.objects.filter(section=student.section)
    
    # Get IDs of assignments the student has already submitted
    submissions = AssignmentSubmission.objects.filter(student=student)
    submitted_ids = list(submissions.values_list('assignment_id', flat=True))
    
    if request.method == 'POST':
        assignment_id = request.POST.get('assignment_id')
        assignment = get_object_or_404(Assignment, id=assignment_id)
        
        if 'submission_file' in request.FILES:
            AssignmentSubmission.objects.create(
                assignment=assignment,
                student=student,
                submission_file=request.FILES['submission_file']
            )
            messages.success(request, "Assignment submitted successfully!")
            return redirect('student_assignments')
            
    return render(request, 'communications/student_assignments.html', {
        'assignments': assignments,
        'submitted_ids': submitted_ids
    })

# Add this function to the bottom of the file

@login_required
@role_required(['TEACHER'])
def view_submissions(request, assignment_id):
    """Teacher view to see all student submissions for a specific assignment."""
    teacher = request.user.teacher_profile
    # Make sure the teacher can only see their own assignment
    assignment = get_object_or_404(Assignment, id=assignment_id, teacher=teacher)
    
    # Get all submissions for this assignment, newest first
    submissions = assignment.submissions.all().order_by('-submitted_at')
    
    return render(request, 'communications/teacher_view_submissions.html', {
        'assignment': assignment,
        'submissions': submissions
    })