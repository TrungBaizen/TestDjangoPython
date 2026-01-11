from rest_framework.views import exception_handler
from rest_framework.response import Response

def custom_exception_handler(exc, context):
    """
    Custom exception handler chuẩn cho tất cả lỗi:
    - DRF exception (ValidationError, NotFound,...)
    - Custom exception có error_code, status_code
    - Lỗi chưa lường trước (500)
    """
    # Bước 1: thử để DRF xử lý trước
    response = exception_handler(exc, context)

    # Nếu là custom exception của mình (có error_code và status_code)
    if hasattr(exc, 'error_code') and hasattr(exc, 'status_code'):
        message = getattr(exc, 'message', str(exc))  # lấy message gốc nếu có
        response = Response({
            "success": False,
            "status_code": exc.status_code,
            "error_code": exc.error_code,
            "errors": getattr(exc, 'errors', None),  # có thể lưu chi tiết lỗi nếu muốn
            "message": message
        }, status=exc.status_code)
        return response

    # Nếu DRF đã trả response (ValidationError, NotFound, etc.)
    if response is not None:
        # Lấy message gốc từ exception
        if hasattr(exc, 'detail'):
            if isinstance(exc.detail, (dict, list)):
                message = exc.detail
            else:
                message = str(exc.detail)
        else:
            message = str(exc)

        response.data = {
            "success": False,
            "status_code": response.status_code,
            "error_code": 1001,  # default code cho lỗi DRF
            "errors": response.data,
            "message": message
        }
        return response

    # Nếu là lỗi chưa lường trước
    return Response({
        "success": False,
        "status_code": 500,
        "error_code": 1999,  # default code cho server error
        "errors": str(exc),
        "message": str(exc)
    }, status=500)
