import re
from django import forms
from .models import Visitor


class VisitorForm(forms.ModelForm):

    class Meta:
        model = Visitor
        fields = [
            'name',
            'email',
            'phone',
            'age',
            'gender',
            'address',
            'aadhar_number',
            'pan_number',
            'photo',
            'purpose',
            'whom_to_meet',
            'visit_date',
        ]

        widgets = {
            'visit_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3
                }
            ),
            'aadhar_number': forms.TextInput(attrs={'class': 'form-control'}),
            'pan_number': forms.TextInput(attrs={'class': 'form-control'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'purpose': forms.Select(attrs={'class': 'form-select'}),
            'whom_to_meet': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_aadhar_number(self):
        aadhar = self.cleaned_data['aadhar_number']

        if not aadhar.isdigit():
            raise forms.ValidationError(
                "Aadhaar must contain only numbers."
            )

        if len(aadhar) != 12:
            raise forms.ValidationError(
                "Aadhaar must be exactly 12 digits."
            )

        return aadhar

    def clean_pan_number(self):
        pan = self.cleaned_data['pan_number'].upper()

        pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]$'

        if not re.match(pattern, pan):
            raise forms.ValidationError(
                "Enter a valid PAN (Example: ABCDE1234F)."
            )

        return pan