from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.accounts.decorators import role_required
from apps.core.models import Subject, Section
from apps.accounts.models import StudentProfile
from .models import AttendanceSession, AttendanceRecord
from datetime import date

@login_required
@role_required(['TEACHER'])
def select_class_for_attendance(request):
    teacher = request.user.teacher_profile
    subjects = teacher.subjects.all()
    sections = Section.objects.all()
    time_slots = AttendanceSession.TIME_SLOTS # Get the time choices
    
    return render(request, 'attendance/select_class.html', {
        'subjects': subjects,
        'sections': sections,
        'time_slots': time_slots # Pass them to the template
    })

@login_required
@role_required(['TEACHER'])
def mark_attendance(request, subject_id, section_id, time_slot):
    subject = get_object_or_404(Subject, id=subject_id)
    section = get_object_or_404(Section, id=section_id)
    teacher = request.user.teacher_profile
    today = date.today()

    # Validate that the time slot is legitimate
    valid_slots = dict(AttendanceSession.TIME_SLOTS)
    if time_slot not in valid_slots:
        messages.error(request, "Invalid time slot selected.")
        return redirect('select_class_for_attendance')
        
    time_slot_display = valid_slots[time_slot]

    # Check if attendance is already marked for this exact hour
    if AttendanceSession.objects.filter(date=today, time_slot=time_slot, subject=subject, section=section).exists():
        messages.warning(request, f"Attendance for {subject.name} in {section} at {time_slot_display} is already marked for today.")
        return redirect('select_class_for_attendance')

    students = StudentProfile.objects.filter(section=section)

    if request.method == 'POST':
        session = AttendanceSession.objects.create(
            date=today, time_slot=time_slot, subject=subject, section=section, teacher=teacher
        )
        for student in students:
            status = request.POST.get(f'status_{student.id}', 'ABSENT')
            AttendanceRecord.objects.create(
                session=session, student=student, status=status
            )
            
        messages.success(request, f"Successfully saved attendance for {time_slot_display}.")
        return redirect('teacher_dashboard')

    return render(request, 'attendance/mark_attendance.html', {
        'students': students, 
        'subject': subject, 
        'section': section,
        'date': today,
        'time_slot_display': time_slot_display # Pass human readable time to template
    })