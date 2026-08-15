from collections import defaultdict
from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .decorators import role_required
# Add this import to the top of apps/accounts/views.py
from apps.attendance.models import AttendanceRecord

@login_required
@role_required(['STUDENT'])
def student_dashboard(request):
    
    # We leave the context empty since the template doesn't need attendance data anymore
    context = {}
    
    return render(request, 'accounts/dashboard_student.html', context)

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    
    def get_success_url(self):
        """Redirect users to their specific dashboard based on their role after login."""
        user = self.request.user
        if user.is_superuser or user.role in ['ADMIN', 'SUPER_ADMIN']:
            return '/dashboard/admin/'
        elif user.role == 'TEACHER':
            return '/dashboard/teacher/'
        elif user.role == 'STUDENT':
            return '/dashboard/student/'
        return '/'

def custom_logout(request):
    logout(request)
    return redirect('login')

# --- Dashboards ---

@login_required
@role_required(['ADMIN', 'SUPER_ADMIN'])
def admin_dashboard(request):
    return render(request, 'accounts/dashboard_admin.html')

@login_required
@role_required(['TEACHER'])
def teacher_dashboard(request):
    return render(request, 'accounts/dashboard_teacher.html')

@login_required
@role_required(['STUDENT'])
def student_dashboard(request):
    return render(request, 'accounts/dashboard_student.html')

from apps.attendance.models import AttendanceRecord # Make sure this is at the very top of your file!

@login_required
@role_required(['STUDENT'])
def student_attendance_history(request):
    # Fetch all records
    records = AttendanceRecord.objects.filter(
        student__user=request.user
    ).select_related(
        'session', 'session__subject'
    ).order_by('-session__date', '-session__time_slot')
    
    # 1. Summary Card Calculations (Kept from earlier)
    total_classes = records.count()
    total_present = records.filter(status__iexact='present').count()
    total_percent = round((total_present / total_classes * 100), 2) if total_classes > 0 else 0
    
    theory_records = records.filter(session__subject__subject_type__icontains='theor')
    theory_classes = theory_records.count()
    theory_present = theory_records.filter(status__iexact='present').count()
    theory_percent = round((theory_present / theory_classes * 100), 2) if theory_classes > 0 else 0
    
    lab_records = records.filter(session__subject__subject_type__icontains='lab')
    lab_classes = lab_records.count()
    lab_present = lab_records.filter(status__iexact='present').count()
    lab_percent = round((lab_present / lab_classes * 100), 2) if lab_classes > 0 else 0

    # 2. MATRIX PIVOT TABLE LOGIC
    # Get unique subjects for column headers
    subjects = list(records.values_list('session__subject__code', flat=True).distinct())
    
    # Build a dictionary to hold data: matrix[date][subject]
    matrix_data = defaultdict(lambda: {
        'subjects': {sub: {'total': 0, 'present': 0} for sub in subjects},
        'day_present': 0,
        'day_total': 0
    })

    # Fill the dictionary
    for record in records:
        date_obj = record.session.date
        subject_name = record.session.subject.code
        is_present = 1 if record.status.lower() == 'present' else 0

        matrix_data[date_obj]['subjects'][subject_name]['total'] += 1
        matrix_data[date_obj]['subjects'][subject_name]['present'] += is_present
        matrix_data[date_obj]['day_total'] += 1
        matrix_data[date_obj]['day_present'] += is_present

    # Convert dictionary into a flat, sorted list for the Django Template
    pivot_table = []
    for date_obj, data in sorted(matrix_data.items(), key=lambda x: x[0], reverse=True):
        row_cells = []
        for sub in subjects:
            cell_data = data['subjects'][sub]
            if cell_data['total'] == 0:
                row_cells.append({'text': 'NC', 'bg_color': ''}) # Not Conducted
            else:
                text = f"{cell_data['present']}/{cell_data['total']}"
                # Light blue for 100%, light red for anything less
                bg_color = "#c3d0f8" if cell_data['present'] == cell_data['total'] else "#f8b4b4"
                row_cells.append({'text': text, 'bg_color': bg_color})
        
        day_text = f"{data['day_present']}/{data['day_total']}"
        day_bg = "#c3d0f8" if data['day_present'] == data['day_total'] else "#f8b4b4"

        pivot_table.append({
            'date': date_obj,
            'cells': row_cells,
            'day_text': day_text,
            'day_bg': day_bg
        })

    context = {
        # Summary Data
        'total_percent': total_percent, 'total_classes': total_classes, 'total_present': total_present,
        'theory_percent': theory_percent, 'theory_classes': theory_classes, 'theory_present': theory_present,
        'lab_percent': lab_percent, 'lab_classes': lab_classes, 'lab_present': lab_present,
        
        # Matrix Data
        'subjects': subjects,
        'pivot_table': pivot_table,
    }
    return render(request, 'accounts/student_attendance_history.html', context)