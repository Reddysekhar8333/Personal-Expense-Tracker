from django import forms
from .models import Expense
from datetime import date

class ExpenseForm(forms.ModelForm):
    date = forms.DateField(
        initial=date.today,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Expense
        fields = ['title', 'amount', 'date', 'description']