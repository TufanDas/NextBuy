from django import forms

from carts.models import CartItem


class CartItemForm(forms.ModelForm):

    class Meta:

        model = CartItem

        fields = [
            'user',
            'product',
            'variations',
            'cart',
            'quantity',
            'is_active'
        ]

        widgets = {

            'user': forms.Select(attrs={
                'class': 'form-select'
            }),

            'product': forms.Select(attrs={
                'class': 'form-select'
            }),

            'variations': forms.SelectMultiple(attrs={
                'class': 'form-select'
            }),

            'cart': forms.Select(attrs={
                'class': 'form-select'
            }),

            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }