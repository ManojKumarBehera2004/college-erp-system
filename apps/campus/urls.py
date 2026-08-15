from django.urls import path
from . import views

urlpatterns = [
    path('my-campus/', views.student_campus, name='student_campus'),
]