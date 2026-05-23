from django import forms

from orders.models import Order


class OrderForm(forms.ModelForm):

    class Meta:

        model = Order

        fields = [

            'user',
            'payment',
            'order_number',
            'first_name',
            'last_name',
            'phone',
            'email',
            'addres_line_1',
            'addres_line_2',
            'country',
            'state',
            'city',
            'order_note',
            'order_total',
            'tax',
            'status',
            'ip',
            'is_ordered'

        ]

        widgets = {

            'user': forms.Select(attrs={
                'class': 'form-select'
            }),

            'payment': forms.Select(attrs={
                'class': 'form-select'
            }),

            'order_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'addres_line_1': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'addres_line_2': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'country': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'state': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'order_note': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'order_total': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'tax': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'status': forms.Select(attrs={
                'class': 'form-select'
            }),

            'ip': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'is_ordered': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }