from django.shortcuts import redirect
from django.http import HttpResponse

def index(request):
    return redirect('/todos')


def webhook(request):
    """Simple webhook endpoint for manual testing.

    Responds 200 OK to GET and POST so external webhook testers can hit
    /webhook/ and verify connectivity.
    """
    if request.method == 'POST':
        return HttpResponse('OK', status=200)
    return HttpResponse('Webhook endpoint', status=200)