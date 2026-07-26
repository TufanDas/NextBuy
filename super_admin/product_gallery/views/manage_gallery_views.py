from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

from store.models import Product

from ..manage_product_gallery_form import ProductGalleryForm

from ..services.manage_gallery_service import (
    ProductGalleryService
)

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageGalleryView(View):

    template_name = 'manage_gallery/manage_gallery.html'

    def get(self, request):

        galleries = ProductGalleryService.get_all_galleries()

        form = ProductGalleryForm()

        context = {

            'galleries': galleries,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        gallery_id = request.POST.get('gallery_id')

        if gallery_id:

            return self.update_gallery(
                request,
                gallery_id
            )

        return self.create_gallery(request)

    def create_gallery(self, request):

        product_id = request.POST.get('product')

        product = Product.objects.get(id=product_id)

        images = request.FILES.getlist('image')

        created_rows = []

        for image in images:

            gallery = ProductGalleryService.create_gallery(
                product,
                image
            )

            row_html = render_to_string(
                'manage_gallery/gallery_row.html',
                {'gallery': gallery}
            )

            created_rows.append(row_html)

        return JsonResponse({

            'status': 'success',
            'message': 'Gallery images uploaded successfully',
            'rows_html': created_rows

        })

    def update_gallery(self, request, gallery_id):

        gallery = ProductGalleryService.get_gallery_by_id(
            gallery_id
        )

        product_id = request.POST.get('product')

        product = Product.objects.get(id=product_id)

        image = request.FILES.get('image')

        updated_gallery = ProductGalleryService.update_gallery(
            gallery,
            product,
            image
        )

        row_html = render_to_string(
            'manage_gallery/gallery_row.html',
            {'gallery': updated_gallery}
        )

        return JsonResponse({

            'status': 'success',
            'message': 'Gallery updated successfully',
            'row_html': row_html,
            'gallery_id': updated_gallery.id

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteGalleryView(View):

    def post(self, request, gallery_id):

        gallery = ProductGalleryService.get_gallery_by_id(
            gallery_id
        )

        ProductGalleryService.delete_gallery(
            gallery
        )

        return JsonResponse({

            'status': 'success',
            'message': 'Gallery deleted successfully'

        })