from django.urls import path
from . import views

urlpatterns = [
    path('select/', views.teacher_select_exam, name='teacher_select_exam'),
    path('enter/<int:exam_id>/<int:subject_id>/<int:section_id>/', views.teacher_enter_marks, name='teacher_enter_marks'),
    path('my-results/', views.student_results, name='student_results'),
]