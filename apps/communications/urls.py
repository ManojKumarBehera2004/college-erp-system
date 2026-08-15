from django.urls import path
from . import views

urlpatterns = [
    path('notices/', views.notice_board, name='notice_board'),
    path('teacher/assignments/', views.teacher_assignments, name='teacher_assignments'),
    path('teacher/assignments/<int:assignment_id>/submissions/', views.view_submissions, name='view_submissions'),
    path('student/assignments/', views.student_assignments, name='student_assignments'),

]