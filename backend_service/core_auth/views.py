from django.http import HttpResponse, JsonResponse
from django.contrib.auth import logout

def health_check(request):
    """
    A simple health check endpoint to verify that the service is running.
    """
    return HttpResponse('{"status": "OK"}', content_type="application/json")

def login_view(request):
    """
    A placeholder login view. In a real application, this would handle user authentication.
    """
    return HttpResponse('{"message": "Login endpoint"}', content_type="application/json")

def logout_view(request):
    """
    A placeholder logout view. In a real application, this would handle user logout.
    """
    logout(request)
    return JsonResponse({"message": "Logout endpoint"}, status=200)

def register_view(request):
    """
    A placeholder register view. In a real application, this would handle user registration.
    """
    return HttpResponse('{"message": "Register endpoint"}', content_type="application/json")