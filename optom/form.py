from django import forms
from .models import *

class OptomClientForm(forms.ModelForm):
    class Meta :
        model = OptomClient
        fields = ['full_name','description']

class OptomProductForm(forms.ModelForm):
    class Meta :
        model = OptomProduct
        fields = ['product','price','product_count','valyuta']

class OptomPaymentForm(forms.ModelForm):
    class Meta :
        model = OptomPayment
        fields = ['optom_pay','valyuta',]

class OldiBerdiClientForm(forms.ModelForm):
    class Meta :
        model = OldiBerdiClient
        fields = ['full_name','description']

class OldiBerdiProductForm(forms.ModelForm):
    class Meta :
        model = OldiBerdiProduct
        fields = ['product','price','product_count','type','valyuta']
