from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from receiver.models import Student
import json

@csrf_exempt
def submit_student(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            # ✅ Required fields
            required_fields = ['name', 'roll_number', 'class_name', 'subject', 'marks']
            missing = [field for field in required_fields if not data.get(field)]

            if missing:
                return JsonResponse(
                    {'error': f'Missing fields: {", ".join(missing)}'},
                    status=400
                )

            # ✅ Optional fields with safe defaults
            email = data.get('email')
            phone = data.get('phone')
            address = data.get('address')
            approved = data.get('approved', False)  # default to False if not provided

            # ✅ Create or update student record
            student, created = Student.objects.update_or_create(
                roll_number=data['roll_number'],
                defaults={
                    'name': data['name'],
                    'student_class': data['class_name'],
                    'subject': data['subject'],
                    'marks': data['marks'],
                    'email': email,
                    'phone': phone,
                    'address': address,
                    'approved': approved
                }
            )

            return JsonResponse(
                {'message': 'Student data saved successfully', 'created': created},
                status=201 if created else 200
            )

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)
