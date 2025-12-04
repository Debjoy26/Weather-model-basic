# predictions/forms.py
from django import forms

class DateForm(forms.Form):
    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Enter a Date (YYYY-MM-DD)'
    )
