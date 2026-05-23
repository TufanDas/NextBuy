from store.models import ReviewRating


class ReviewService:

    @staticmethod
    def get_all_reviews():

        return ReviewRating.objects.select_related(
            'product',
            'user'
        ).all().order_by('-id')

    @staticmethod
    def get_review_by_id(review_id):

        return ReviewRating.objects.get(id=review_id)

    @staticmethod
    def create_review(form):

        return form.save()

    @staticmethod
    def update_review(form):

        return form.save()

    @staticmethod
    def delete_review(review):

        review.delete()