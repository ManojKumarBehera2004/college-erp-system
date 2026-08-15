from django.urls import path
from . import views

urlpatterns = [
    path('drives/', views.student_placements, name='student_placements'),
]