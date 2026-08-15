from django.urls import path
from . import views

urlpatterns = [
    path('my-fees/', views.student_fees, name='student_fees'),
]