from store.models import ReviewRating


def get_review(user_id, product_id):
    """
    Get existing review (DB read)
    """
    try:
        return ReviewRating.objects.get(
            user__id=user_id,
            product__id=product_id
        )
    except ReviewRating.DoesNotExist:
        return None


def create_review(user_id, product_id, cleaned_data, ip):
    """
    Create new review (DB write)
    """
    review = ReviewRating.objects.create(
        subject=cleaned_data['subject'],
        rating=cleaned_data['rating'],
        review=cleaned_data['review'],
        ip=ip,
        product_id=product_id,
        user_id=user_id
    )
    return review


def update_review(form):
    """
    Update existing review (DB write via form instance)
    """
    return form.save()