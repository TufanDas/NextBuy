from django import forms

from store.models import ReviewRating


class ReviewRatingForm(forms.ModelForm):

    class Meta:

        model = ReviewRating

        fields = [
            'product',
            'user',
            'subject',
            'review',
            'rating',
            'status'
        ]

        widgets = {

            'product': forms.Select(attrs={
                'class': 'form-select'
            }),

            'user': forms.Select(attrs={
                'class': 'form-select'
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'review': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),

            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.1',
                'min': '0',
                'max': '5'
            }),

            'status': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

        }