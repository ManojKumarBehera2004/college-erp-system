from django.contrib import admin
from .models import FeeInvoice, FeePayment

class FeePaymentInline(admin.TabularInline):
    model = FeePayment
    extra = 0
    readonly_fields = ('payment_date',)

@admin.register(FeeInvoice)
class FeeInvoiceAdmin(admin.ModelAdmin):
    list_display = ('student', 'title', 'fee_type', 'total_amount', 'total_paid', 'pending_amount', 'is_fully_paid', 'due_date')
    list_filter = ('fee_type', 'due_date')
    search_fields = ('student__user__username', 'student__roll_number', 'title')
    inlines = [FeePaymentInline]

@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'amount', 'payment_method', 'payment_date', 'transaction_id', 'is_successful')
    list_filter = ('payment_method', 'is_successful', 'payment_date')
    search_fields = ('transaction_id', 'invoice__student__user__username')