from django.core.validators import RegexValidator
from django.db import models
phone_validator = RegexValidator(regex=r'^\d+$', message='Faqat raqam kiriting')
class Clients(models.Model):
    full_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    phone_number1 = models.CharField(validators=[phone_validator],max_length=13,blank=True,null=True)
    phone_number2= models.TextField(blank=True,null=True)
    address = models.TextField()
    category = models.CharField(max_length=30 )
    work = models.TextField(blank=True,null=True)

    is_blacklisted = models.BooleanField(default=False)
    blacklist_reason = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.full_name

