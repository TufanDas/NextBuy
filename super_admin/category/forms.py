from django import forms
from category.models import Category


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['category_name', 'slug', 'description', 'cat_image']

        widgets = {
            'category_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Category Name'
            }),

            'slug': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Slug'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description'
            }),
        }