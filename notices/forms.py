from django import forms
from .models import Notice


class NoticeForm(forms.ModelForm):

    class Meta:

        model = Notice

        fields = '__all__'

        widgets = {
            'date': forms.DateInput(
                attrs={'type': 'date'}
            )
        }