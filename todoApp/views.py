from django.shortcuts import redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json

def index(request):
    return redirect('/todos')

@csrf_exempt
def cloudflare_webhook(request):
    """
    Simple endpoint to receive Cloudflare public webhook POSTs.
    Returns 200 and echoes back some info for debugging.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST allowed', 'method': request.method}, status=405)

    content_type = request.META.get('CONTENT_TYPE', '')
    body = None
    try:
        if 'application/json' in content_type:
            body = json.loads(request.body.decode('utf-8')) if request.body else None
        else:
            # For form-encoded data, return a dict copy
            body = request.POST.dict() if request.POST else (request.body.decode('utf-8') if request.body else None)
    except Exception as e:
        body = {'_raw_body': request.body.decode('utf-8', errors='replace'), '_error': str(e)}

    # Return minimal acknowledgement
    return JsonResponse({'received': True, 'content_type': content_type, 'body': body})