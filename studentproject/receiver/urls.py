from django.urls import path
from .views import show_all_students

urlpatterns = [
    path('list/', show_all_students, name='show_all_students'),
]
