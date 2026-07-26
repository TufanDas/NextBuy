from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

from ..manage_product_variations_form import VariationForm

from ..services.manage_variation_service import (
    VariationService
)

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageVariationView(View):

    template_name = 'manage_variation/manage_variation.html'

    def get(self, request):

        variations = VariationService.get_all_variations()

        form = VariationForm()

        context = {

            'variations': variations,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        variation_id = request.POST.get('variation_id')

        if variation_id:

            return self.update_variation(
                request,
                variation_id
            )

        return self.create_variation(request)

    def create_variation(self, request):

        form = VariationForm(
            request.POST
        )

        if form.is_valid():

            variation = VariationService.create_variation(form)

            row_html = render_to_string(
                'manage_variation/variation_row.html',
                {'variation': variation}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Variation created successfully',
                'row_html': row_html

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })

    def update_variation(self, request, variation_id):

        variation = VariationService.get_variation_by_id(
            variation_id
        )

        form = VariationForm(
            request.POST,
            instance=variation
        )

        if form.is_valid():

            updated_variation = VariationService.update_variation(
                form
            )

            row_html = render_to_string(
                'manage_variation/variation_row.html',
                {'variation': updated_variation}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Variation updated successfully',
                'row_html': row_html,
                'variation_id': updated_variation.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteVariationView(View):

    def post(self, request, variation_id):

        variation = VariationService.get_variation_by_id(
            variation_id
        )

        VariationService.delete_variation(
            variation
        )

        return JsonResponse({

            'status': 'success',
            'message': 'Variation deleted successfully'

        })