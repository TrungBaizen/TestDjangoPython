from django.http import JsonResponse

def handler400(request, exception=None):
    return JsonResponse({
        "success": False,
        "error": {
            "code": 400,
            "message": "Bad Request"
        }
    }, status=400)


def handler403(request, exception=None):
    return JsonResponse({
        "success": False,
        "error": {
            "code": 403,
            "message": "Permission Denied"
        }
    }, status=403)


def handler404(request, exception=None):
    return JsonResponse({
        "success": False,
        "error": {
            "code": 404,
            "message": "Not Found"
        }
    }, status=404)


def handler500(request):
    return JsonResponse({
        "success": False,
        "error": {
            "code": 500,
            "message": "Internal Server Error"
        }
    }, status=500)
