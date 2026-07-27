from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from ..services.manage_category_service import CategoryService
from super_admin.category.forms import CategoryForm

category_service = CategoryService() # class based service

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class CategoryPageView(View):

    def get(self, request):
        categories = category_service.get_all_categories()
        form = CategoryForm()

        context = {
            'categories': categories,
            'form': form
        }

        return render(request, 'categories/category.html', context)


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class CategoryCreateView(View):

    def post(self, request):

        form = CategoryForm(request.POST, request.FILES)
        print("Post data:", request.POST)

        if form.is_valid():

            CategoryService.create_category(
                request.POST,
                request.FILES
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Category created successfully'
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class CategoryUpdateView(View):

    def post(self, request, pk):

        category = CategoryService.get_category_by_id(pk)

        form = CategoryForm(
            request.POST,
            request.FILES,
            instance=category
        )

        if form.is_valid():

            CategoryService.update_category(
                category,
                request.POST,
                request.FILES
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Category updated successfully'
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class CategoryDeleteView(View):

    def post(self, request, pk):

        category = CategoryService.get_category_by_id(pk)

        CategoryService.delete_category(category)

        return JsonResponse({
            'status': 'success',
            'message': 'Category deleted successfully'
        })