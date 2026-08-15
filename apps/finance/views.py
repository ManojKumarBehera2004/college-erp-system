from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import role_required
from .models import FeeInvoice

@login_required
@role_required(['STUDENT'])
def student_fees(request):
    """View for students to see their fee invoices and payment history."""
    student = request.user.student_profile
    invoices = FeeInvoice.objects.filter(student=student)
    
    # Calculate global totals for the dashboard summary
    total_billed = sum(inv.total_amount for inv in invoices)
    total_paid = sum(inv.total_paid for inv in invoices)
    total_pending = total_billed - total_paid

    return render(request, 'finance/student_fees.html', {
        'invoices': invoices,
        'total_billed': total_billed,
        'total_paid': total_paid,
        'total_pending': total_pending
    })