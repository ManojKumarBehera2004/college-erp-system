from django.db import models
from django.utils import timezone
from decimal import Decimal

class FeeInvoice(models.Model):
    FEE_TYPES = (
        ('TUITION', 'Tuition Fee'),
        ('HOSTEL', 'Hostel Fee'),
        ('LIBRARY', 'Library Fee'),
        ('EXAM', 'Examination Fee'),
        ('OTHER', 'Miscellaneous Fee'),
    )

    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE, related_name='invoices')
    title = models.CharField(max_length=200, help_text="e.g., Semester 7 Tuition Fee")
    fee_type = models.CharField(max_length=20, choices=FEE_TYPES, default='TUITION')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    created_at = models.DateTimeField(default=timezone.now)
    
    # We don't store "paid amount" directly as a field here; 
    # we calculate it on the fly from the Payment model to prevent database mismatch errors.
    
    class Meta:
        ordering = ['-created_at']

    @property
    def total_paid(self):
        # Calculates the sum of all successful payments for this invoice
        payments = self.payments.filter(is_successful=True)
        return sum(payment.amount for payment in payments) if payments else Decimal('0.00')

    @property
    def pending_amount(self):
        return self.total_amount - self.total_paid

    @property
    def is_fully_paid(self):
        return self.pending_amount <= 0

    def __str__(self):
        return f"{self.student.user.username} - {self.title} (Due: {self.due_date})"


class FeePayment(models.Model):
    PAYMENT_METHODS = (
        ('CASH', 'Cash'),
        ('BANK_TRANSFER', 'Bank Transfer'),
        ('UPI', 'UPI'),
        ('CARD', 'Credit/Debit Card'),
    )

    invoice = models.ForeignKey(FeeInvoice, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(default=timezone.now)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    transaction_id = models.CharField(max_length=100, blank=True, null=True, help_text="Bank Ref No. or UPI ID")
    is_successful = models.BooleanField(default=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.invoice.student.user.username} paid {self.amount} for {self.invoice.title}"