from functools import wraps
from django.http import JsonResponse

def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != request.user.Role.ADMIN:
            return JsonResponse(
                {
                    "status": "error",
                    "message": "Permission denied",
                },
                status=403,
            )

        return view_func(request, *args, **kwargs)

    return _wrapped_view