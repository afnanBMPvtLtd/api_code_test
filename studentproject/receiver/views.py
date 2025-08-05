from django.http import JsonResponse
from receiver.models import Student

def show_all_students(request):
    if request.method == 'GET':
        students = Student.objects.all().values(
            'name',
            'roll_number',
            'student_class',
            'subject',
            'marks',
            'email',
            'phone',
            'address',
            'approved'
        )
        return JsonResponse(list(students), safe=False)

    return JsonResponse({'error': 'Only GET allowed'}, status=405)
