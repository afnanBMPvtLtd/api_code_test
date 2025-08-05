from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from receiver.models import Student 

def homepage(request):
    students = Student.objects.all()

    html = """
    <html>
    <head>
        <title>Student List</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            th, td { padding: 10px; border: 1px solid #ccc; text-align: left; }
            th { background-color: #f4f4f4; }
            tr:hover { background-color: #f9f9f9; }
            h1 { text-align: center; }
        </style>
    </head>
    <body>
        <h1>Student List</h1>
        <table>
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Roll Number</th>
                    <th>Class</th>
                    <th>Subject</th>
                    <th>Marks</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Address</th>
                    <th>Approved</th>
                </tr>
            </thead>
            <tbody>
    """

    for student in students:
        html += f"""
            <tr>
                <td>{student.name}</td>
                <td>{student.roll_number}</td>
                <td>{student.student_class}</td>
                <td>{student.subject}</td>
                <td>{student.marks}</td>
                <td>{student.email or ''}</td>
                <td>{student.phone or ''}</td>
                <td>{student.address or ''}</td>
                <td>{"Yes" if student.approved else "No"}</td>
            </tr>
        """

    html += """
            </tbody>
        </table>
    </body>
    </html>
    """

    return HttpResponse(html)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('sender/', include('sender.urls')),
    path('receiver/', include('receiver.urls')),
    path('', homepage, name='homepage'),
]
