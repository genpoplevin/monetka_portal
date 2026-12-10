from django import forms
from .models import HRRequest


class HRRequestForm(forms.ModelForm):
    class Meta:
        model = HRRequest
        fields = ['req_type', 'period_or_days', 'comment']
        widgets = {
            'req_type': forms.Select(attrs={'class': 'form-select'}),
            'period_or_days': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Например: 2026 год или 14 дней'
                }
            ),
            'comment': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 2,
                    'placeholder': 'Дополнительные пожелания...'
                }
            ),
        }
