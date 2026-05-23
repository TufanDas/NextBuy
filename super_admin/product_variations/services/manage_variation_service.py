from store.models import Variation


class VariationService:

    @staticmethod
    def get_all_variations():

        return Variation.objects.select_related(
            'product'
        ).all().order_by('-id')

    @staticmethod
    def get_variation_by_id(variation_id):

        return Variation.objects.get(id=variation_id)

    @staticmethod
    def create_variation(form):

        return form.save()

    @staticmethod
    def update_variation(form):

        return form.save()

    @staticmethod
    def delete_variation(variation):

        variation.delete()