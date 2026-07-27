from functools import wraps
from django.http import JsonResponse
from django.shortcuts import redirect

def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != request.user.Role.ADMIN:
            return redirect('home')
        #     return JsonResponse(
        #         {
        #             "status": "error",
        #             "message": "Permission denied",
        #         },
        #         status=403,
        #     )

        return  view_func(request, *args, **kwargs)

    return _wrapped_view


def customer_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != request.user.Role.CUSTOMER:
            return JsonResponse(
                {
                    "status": "error",
                    "message": "Permission denied",
                },
                status=403,
            )

        return view_func(request, *args, **kwargs)

    return _wrapped_view

def staff_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != request.user.Role.STAFF:
            return JsonResponse(
                {
                    "status": "error",
                    "message": "Permission denied",
                },
                status=403,
            )

        return view_func(request, *args, **kwargs)

    return _wrapped_view

def seller_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != request.user.Role.SELLER:
            return JsonResponse(
                {
                    "status": "error",
                    "message": "Permission denied",
                },
                status=403,
            )

        return view_func(request, *args, **kwargs)

    return _wrapped_view