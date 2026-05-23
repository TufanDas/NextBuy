from category.models import Category


class CategoryService:

    @staticmethod
    def get_all_categories():
        return Category.objects.all().order_by('-id')

    @staticmethod
    def create_category(data, files):
        return Category.objects.create(
            category_name=data.get('category_name'),
            slug=data.get('slug'),
            description=data.get('description'),
            cat_image=files.get('cat_image')
        )

    @staticmethod
    def get_category_by_id(category_id):
        return Category.objects.get(id=category_id)

    @staticmethod
    def update_category(category, data, files):

        category.category_name = data.get('category_name')
        category.slug = data.get('slug')
        category.description = data.get('description')

        if files.get('cat_image'):
            category.cat_image = files.get('cat_image')

        category.save()
        return category

    @staticmethod
    def delete_category(category):
        category.delete()