from django.urls import path
from . import views

urlpatterns = [
    path('select-class/', views.select_class_for_attendance, name='select_class_for_attendance'),
    # Added time_slot to the path parameter
    path('mark/<int:subject_id>/<int:section_id>/<str:time_slot>/', views.mark_attendance, name='mark_attendance'), 
]