from django import forms
from accounts.models import Account


class UserUpdateForm(forms.ModelForm):

    class Meta:

        model = Account

        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'phone_number',
            'is_active',
            'is_staff',
            'is_admin',
            'is_superadmin'
        ]

        widgets = {

            'first_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'username': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'phone_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

            'is_staff': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

            'is_admin': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

            'is_superadmin': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }