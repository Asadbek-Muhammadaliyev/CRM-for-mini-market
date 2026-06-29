from .models import *
from django import forms
class ContractsForm(forms.ModelForm):
    class Meta :
        model = Contracts
        fields = ["product","valyuta","begin_pay","debt","created_at",
                    "description","image","price","month",]


class ContractDescriptionForm(forms.ModelForm):
    class Meta:
        model = Contracts
        fields = ["description"]