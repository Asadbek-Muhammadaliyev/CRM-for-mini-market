from django.forms import ModelForm

from .models import *


class ClientForm(ModelForm):
    class Meta :
        model = Clients
        fields = ['full_name','birth_date','phone_number1','phone_number2','address','work']