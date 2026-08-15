from django.urls import path
from . import views

urlpatterns = [
    path('', views.reports_dashboard, name='reports_dashboard'),
    path('students/excel/', views.export_students_excel, name='export_students_excel'),
    path('students/pdf/', views.export_students_pdf, name='export_students_pdf'),
]