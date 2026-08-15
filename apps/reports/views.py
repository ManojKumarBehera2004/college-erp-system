import openpyxl
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import role_required
from apps.accounts.models import StudentProfile

# PDF Generation imports
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle

@login_required
@role_required(['SUPER_ADMIN', 'ADMIN'])
def reports_dashboard(request):
    """View to show available reporting options."""
    return render(request, 'reports/dashboard.html')

@login_required
@role_required(['SUPER_ADMIN', 'ADMIN'])
def export_students_excel(request):
    """Generates and downloads an Excel file of all students."""
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="student_master_list.xlsx"'
    
    workbook = openpyxl.Workbook()
    worksheet = workbook.active
    worksheet.title = "Students"
    
    # Define Column Headers
    columns = ['Roll Number', 'Full Name', 'Email', 'Gender', 'Department', 'Semester', 'Section']
    worksheet.append(columns)
    
    # Fetch Data efficiently using select_related
    students = StudentProfile.objects.select_related('user', 'department', 'current_semester', 'section').all()
    
    for student in students:
        dept = student.department.code if student.department else 'N/A'
        sem = student.current_semester.number if student.current_semester else 'N/A'
        sec = student.section.name if student.section else 'N/A'
        
        worksheet.append([
            student.roll_number or 'N/A',
            student.user.get_full_name() or student.user.username,
            student.user.email,
            student.get_gender_display(),
            dept,
            sem,
            sec
        ])
        
    workbook.save(response)
    return response

@login_required
@role_required(['SUPER_ADMIN', 'ADMIN'])
def export_students_pdf(request):
    """Generates and downloads a PDF file of all students."""
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="student_master_list.pdf"'
    
    # Create the PDF document
    doc = SimpleDocTemplate(response, pagesize=letter)
    elements = []
    
    # Data container starting with headers
    data = [['Roll No.', 'Name', 'Department', 'Semester']]
    
    students = StudentProfile.objects.filter(user__role='STUDENT').select_related('user', 'department', 'current_semester', 'section')
    for student in students:
        dept = student.department.code if student.department else 'N/A'
        sem = str(student.current_semester.number) if student.current_semester else 'N/A'
        
        data.append([
            student.roll_number or 'N/A',
            student.user.get_full_name() or student.user.username,
            dept,
            sem
        ])
        
    # Create the table and style it
    table = Table(data, colWidths=[100, 200, 100, 100])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d6efd')), # Bootstrap Primary Blue
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f8f9fa')),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    elements.append(table)
    doc.build(elements)
    
    return response