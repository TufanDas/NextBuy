from store.models import Product

class ProductService:

    @staticmethod
    def get_all_products():
        return Product.objects.select_related('category').all().order_by('-id')

    @staticmethod
    def get_product_by_id(product_id):
        return Product.objects.get(id=product_id)

    @staticmethod
    def create_product(form):
        return form.save()

    @staticmethod
    def update_product(product, form):
        return form.save()

    @staticmethod
    def delete_product(product):
        product.delete()