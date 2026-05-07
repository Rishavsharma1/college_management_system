from django import forms
from .models import Faculty


class FacultyForm(forms.ModelForm):

    class Meta:

        model = Faculty

        fields = '__all__'

        widgets = {

            'joined_date': forms.DateInput(
                attrs={'type': 'date'}
            )

        }