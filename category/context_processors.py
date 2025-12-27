from .models import Category

def menu_links(request):
    links = Category.objects.all()
    # print(f"The dictionery date is : {dict(links=links)}")
    return dict(links=links)