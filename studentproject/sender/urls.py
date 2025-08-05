from django.urls import path
from .views import submit_student

urlpatterns = [
    path('submit/', submit_student, name='submit_student'),
]
