from django.http import HttpResponse

def health_check(request):
    """
    A simple health check endpoint to verify that the service is running.
    """
    return HttpResponse('{"status": "OK"}', content_type="application/json")
