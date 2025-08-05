from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from receiver.models import Student  # ✅ Use the shared model from receiver

def homepage(request):
    students = Student.objects.all()
    html = "<h1>Student List</h1><ul>"
    for student in students:
        html += (
            f"<li>{student.name} ({student.roll_number}) - "
            f"Class: {student.student_class}, Subject: {student.subject}, "
            f"Marks: {student.marks}</li>"
        )
    html += "</ul>"
    return HttpResponse(html)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sender/', include('sender.urls')),
    path('receiver/', include('receiver.urls')),
    path('', homepage, name='homepage'),
]
