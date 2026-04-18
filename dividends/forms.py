from django import forms
from .models import Ticker, Dividend


class TickerForm(forms.ModelForm):
    class Meta:
        model = Ticker
        fields = ["symbol", "name", "sector", "shares", "cost_basis", "current_price"]
        widgets = {
            "symbol": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. AAPL"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Apple Inc."}),
            "sector": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Technology"}),
            "shares": forms.NumberInput(attrs={"class": "form-control", "step": "0.0001"}),
            "cost_basis": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "current_price": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
        }


class DividendForm(forms.ModelForm):
    class Meta:
        model = Dividend
        fields = ["ticker", "amount_per_share", "ex_date", "pay_date", "frequency"]
        widgets = {
            "ticker": forms.Select(attrs={"class": "form-select"}),
            "amount_per_share": forms.NumberInput(attrs={"class": "form-control", "step": "0.0001"}),
            "ex_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "pay_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "frequency": forms.Select(attrs={"class": "form-select"}),
        }
