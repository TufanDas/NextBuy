from django import forms

from orders.models import Payment


class PaymentForm(forms.ModelForm):

    class Meta:

        model = Payment

        fields = [
            'user',
            'payment_id',
            'payment_method',
            'amount_paid',
            'status'
        ]

        widgets = {

            'user': forms.Select(attrs={
                'class': 'form-select'
            }),

            'payment_id': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'payment_method': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'amount_paid': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'status': forms.TextInput(attrs={
                'class': 'form-control'
            }),

        }