from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.accounts.decorators import role_required
from apps.core.models import Subject, Section
from apps.accounts.models import StudentProfile
from .models import Exam, Marks
from decimal import Decimal

@login_required
@role_required(['TEACHER'])
def teacher_select_exam(request):
    """Teacher selects the Exam, Subject, and Section to enter marks."""
    exams = Exam.objects.filter(is_published=False) # Only allow entry for unpublished exams
    subjects = request.user.teacher_profile.subjects.all()
    sections = Section.objects.all()
    
    return render(request, 'examinations/teacher_select.html', {
        'exams': exams, 'subjects': subjects, 'sections': sections
    })

@login_required
@role_required(['TEACHER'])
def teacher_enter_marks(request, exam_id, subject_id, section_id):
    """View to bulk enter marks for a class."""
    exam = get_object_or_404(Exam, id=exam_id)
    subject = get_object_or_404(Subject, id=subject_id)
    section = get_object_or_404(Section, id=section_id)
    teacher = request.user.teacher_profile
    
    students = StudentProfile.objects.filter(section=section)
    
    # Get existing marks if they exist
    existing_marks = {m.student_id: m for m in Marks.objects.filter(exam=exam, subject=subject)}

    if request.method == 'POST':
        for student in students:
            internal = request.POST.get(f'internal_{student.id}', 0)
            external = request.POST.get(f'external_{student.id}', 0)
            
            # Use update_or_create to either make a new record or update an existing one
            mark_obj, created = Marks.objects.update_or_create(
                exam=exam, student=student, subject=subject,
                defaults={
                    'teacher': teacher,
                    'internal_marks': Decimal(internal or 0),
                    'external_marks': Decimal(external or 0)
                }
            )
        messages.success(request, f"Marks successfully saved for {subject.name}.")
        return redirect('teacher_dashboard')

    return render(request, 'examinations/teacher_enter_marks.html', {
        'exam': exam, 'subject': subject, 'section': section, 
        'students': students, 'existing_marks': existing_marks
    })

@login_required
@role_required(['STUDENT'])
def student_results(request):
    """Student views their own published results."""
    student = request.user.student_profile
    # Only show marks for exams that have been published by the admin
    published_exams = Exam.objects.filter(is_published=True)
    marks = Marks.objects.filter(student=student, exam__in=published_exams).order_by('-exam__start_date')
    
    # Group marks by exam for easy display
    results_by_exam = {}
    for mark in marks:
        if mark.exam not in results_by_exam:
            results_by_exam[mark.exam] = []
        results_by_exam[mark.exam].append(mark)
        
    return render(request, 'examinations/student_results.html', {
        'results_by_exam': results_by_exam
    })