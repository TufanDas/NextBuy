from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

from ..manage_review_rating_form import ReviewRatingForm

from ..services.manage_review_service import (
    ReviewService
)

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageReviewView(View):

    template_name = 'manage_review/manage_review.html'

    def get(self, request):

        reviews = ReviewService.get_all_reviews()

        form = ReviewRatingForm()

        context = {

            'reviews': reviews,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        review_id = request.POST.get('review_id')

        if review_id:

            return self.update_review(
                request,
                review_id
            )

        return self.create_review(request)

    def create_review(self, request):

        form = ReviewRatingForm(
            request.POST
        )

        if form.is_valid():

            review = ReviewService.create_review(
                form
            )

            row_html = render_to_string(
                'manage_review/review_row.html',
                {'review': review}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Review created successfully',
                'row_html': row_html

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })

    def update_review(self, request, review_id):

        review = ReviewService.get_review_by_id(
            review_id
        )

        form = ReviewRatingForm(
            request.POST,
            instance=review
        )

        if form.is_valid():

            updated_review = ReviewService.update_review(
                form
            )

            row_html = render_to_string(
                'manage_review/review_row.html',
                {'review': updated_review}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Review updated successfully',
                'row_html': row_html,
                'review_id': updated_review.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteReviewView(View):

    def post(self, request, review_id):

        review = ReviewService.get_review_by_id(
            review_id
        )

        ReviewService.delete_review(
            review
        )

        return JsonResponse({

            'status': 'success',
            'message': 'Review deleted successfully'

        })