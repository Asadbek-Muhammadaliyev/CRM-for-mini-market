from django.db import models
from clients.models import Clients
from decimal import Decimal
class Contracts(models.Model):
    CHOICE_CATEGORY =[
        ('birlik','Birlik'),
        ('muddatli','Muddatli'),
        ('xarbiy','Xarbiy'),
    ]
    client = models.ForeignKey(Clients, on_delete=models.CASCADE, related_name='contracts',db_index=True)
    product = models.TextField()
    valyuta = models.CharField(max_length=20)

    begin_pay = models.PositiveIntegerField()
    debt = models.PositiveIntegerField()

    # boshlang‘ich qarz (o‘zgarmaydi)
    original_debt = models.PositiveIntegerField(blank=True, null=True)

    category = models.CharField(max_length=150 ,choices=CHOICE_CATEGORY)
    created_at = models.DateField()
    description = models.TextField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    #  oylik to‘lov (STATIC)
    price = models.PositiveIntegerField(default=0, blank=True, null=True)
    month_pay = models.DecimalField(decimal_places=2,max_digits=20,default=0)

    month = models.PositiveIntegerField(default=1, blank=True, null=True)

    def __str__(self):
        return self.client.full_name


    def save(self, *args, **kwargs):
        recalc = kwargs.pop('recalc', True)

        #  faqat yangi bo‘lsa yoki haqiqatan o‘zgargan bo‘lsa
        if recalc:
            # original_debt faqat kerak bo‘lsa yangilanadi
            if not self.original_debt or self.original_debt != self.debt:
                self.original_debt = self.debt

            if self.category == 'birlik':
                self.month = None
                self.month_pay = self.debt
            else:
                if self.month and self.month > 0:
                    #  float emas → Decimal (tezroq va to‘g‘ri)
                    self.month_pay = Decimal(self.original_debt) / Decimal(self.month)
                else:
                    self.month_pay = 0

        super().save(*args, **kwargs)


class CustomPayment(models.Model):
    contract = models.ForeignKey(Contracts, on_delete=models.CASCADE)
    date = models.DateField()
    amount = models.IntegerField(null=True, blank=True)



