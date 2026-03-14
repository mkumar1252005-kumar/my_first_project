from django.http import JsonResponse

def student_api(request):
    data = {
        "name": "Agastin",
        "course": "IT",
        "college": "TCET"
    }
    return JsonResponse(data)