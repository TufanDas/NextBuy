from django import forms

from orders.models import OrderProduct


class OrderProductForm(forms.ModelForm):

    class Meta:

        model = OrderProduct

        fields = [

            'order',
            'payment',
            'user',
            'product',
            'variations',
            'quantity',
            'product_price',
            'ordered'

        ]

        widgets = {

            'order': forms.Select(attrs={
                'class': 'form-select'
            }),

            'payment': forms.Select(attrs={
                'class': 'form-select'
            }),

            'user': forms.Select(attrs={
                'class': 'form-select'
            }),

            'product': forms.Select(attrs={
                'class': 'form-select'
            }),

            'variations': forms.SelectMultiple(attrs={
                'class': 'form-select'
            }),

            'quantity': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'product_price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'ordered': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }