from django.http import JsonResponse  # type: ignore

def api_root(request):
    """Root API endpoint"""
    if request.method not in ["GET", "OPTIONS"]:
        return JsonResponse({"error": "Method not allowed"}, status=405)
    return JsonResponse({
        "message": "Smart Poultry API is running!",
        "status": "ok"
    })