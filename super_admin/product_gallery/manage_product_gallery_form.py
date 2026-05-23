from django import forms

from store.models import ProductGallery


class MultipleFileInput(forms.ClearableFileInput):

    allow_multiple_selected = True


class ProductGalleryForm(forms.ModelForm):

    class Meta:

        model = ProductGallery

        fields = [
            'product',
            'image'
        ]

        widgets = {

            'product': forms.Select(attrs={
                'class': 'form-select'
            }),

            'image': MultipleFileInput(attrs={

                'class': 'form-control',
                'id': 'imageInput'

            })

        }