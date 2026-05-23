from django import forms

from store.models import Variation


class VariationForm(forms.ModelForm):

    class Meta:

        model = Variation

        fields = [
            'product',
            'variation_category',
            'variation_value',
            'is_active'
        ]

        widgets = {

            'product': forms.Select(attrs={
                'class': 'form-select'
            }),

            'variation_category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'variation_value': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }