from django import forms
from app.models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'phone_number', 'course', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Ismingiz',
                'class': 'form-input',
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': '90-123-4567',
                'class': 'form-input',
            }),
            'course': forms.Select(attrs={
                'class': 'form-select',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Qo\'shimcha xabar (ixtiyoriy)',
                'class': 'form-textarea',
                'rows': 3,
            }),
        }
        labels = {
            'name': 'Ism',
            'phone_number': 'Telefon raqam',
            'course': 'Kurs',
            'message': 'Xabar',
        }
