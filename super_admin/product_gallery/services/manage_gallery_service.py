from store.models import ProductGallery


class ProductGalleryService:

    @staticmethod
    def get_all_galleries():

        return ProductGallery.objects.select_related(
            'product'
        ).all().order_by('-id')

    @staticmethod
    def create_gallery(product, image):

        return ProductGallery.objects.create(
            product=product,
            image=image
        )

    @staticmethod
    def get_gallery_by_id(gallery_id):

        return ProductGallery.objects.get(id=gallery_id)

    @staticmethod
    def update_gallery(gallery, product, image=None):

        gallery.product = product

        if image:

            gallery.image = image

        gallery.save()

        return gallery

    @staticmethod
    def delete_gallery(gallery):

        gallery.delete()