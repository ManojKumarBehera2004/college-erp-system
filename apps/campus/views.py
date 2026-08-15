from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import role_required

@login_required
@role_required(['STUDENT'])
def student_campus(request):
    """View for students to see their hostel and library data."""
    student = request.user.student_profile
    today = request.user.student_profile # We just need this for a reference, actual date logic handled in template
    
    # Safely try to get the hostel allocation (if it doesn't exist, they are a day scholar)
    hostel_allocation = getattr(student, 'hostel_allocation', None)
    
    # Get all books they currently have checked out
    active_books = student.issued_books.filter(is_returned=False)
    past_books = student.issued_books.filter(is_returned=True)
    
    return render(request, 'campus/student_campus.html', {
        'allocation': hostel_allocation,
        'active_books': active_books,
        'past_books': past_books,
    })