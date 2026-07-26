from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from ..services.manage_product_service import ProductService

from ..manage_product_forms import ProductForm

category_service = ProductService() # class based service

from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ProductView(View):

    template_name = 'product/product_crud.html'

    def get(self, request):

        form = ProductForm()

        products = ProductService.get_all_products()

        context = {
            'form': form,
            'products': products
        }

        return render(request, 'product/product_crud.html', context)

    # create and update in one vew
    def post(self, request):

        product_id = request.POST.get('product_id')

        if product_id:

            return self.update_product(request, product_id)

        return self.create_product(request)

    def create_product(self, request):

        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():

            product = ProductService.create_product(form)
            
            row_html = render_to_string(
                'product/product_row.html',
                {'product': product}
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Product created successfully',
                'row_html': row_html
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

    def update_product(self, request, product_id):

        product = ProductService.get_product_by_id(product_id)

        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():

            updated_product = ProductService.update_product(product, form)

            row_html = render_to_string(
                'product/product_row.html',
                {'product': updated_product}
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Product updated successfully',
                'row_html': row_html,
                'product_id': updated_product.id
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ProductDeleteView(View):

    def post(self, request, product_id):

        product = ProductService.get_product_by_id(product_id)

        ProductService.delete_product(product)

        return JsonResponse({
            'status': 'success',
            'message': 'Product deleted successfully'
        })