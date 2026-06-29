from django.db import models


class OptomClient(models.Model):
    full_name = models.CharField(max_length=150)
    description = models.CharField(max_length=150)

    def __str__(self):
        return self.full_name

    @property
    def total_uzs_paid(self):
        return sum(
            p.optom_pay for p in self.optom_pay.filter(valyuta='uzs')
        )

    @property
    def total_usd_paid(self):
        return sum(
            p.optom_pay for p in self.optom_pay.filter(valyuta='usd')
        )

    @property
    def uzs_debt(self):
        products = self.optom.filter(valyuta='uzs')
        payments = self.optom_pay.filter(valyuta='uzs')

        total_price = sum(p.price for p in products)
        total_pay = sum(p.optom_pay for p in payments if p.valyuta == 'uzs')

        return total_price - total_pay

    @property
    def usd_debt(self):
        products = self.optom.filter(valyuta='usd')
        payments = self.optom_pay.filter(valyuta='usd')

        total_price = sum(p.price for p in products)
        total_pay = sum(p.optom_pay for p in payments if p.valyuta == 'usd')

        return total_price - total_pay

class OptomProduct(models.Model):
    MONEY_CHOICES=[
        ('uzs',"So'm"),
        ('usd',"Dollar"),
    ]
    client = models.ForeignKey(OptomClient, on_delete=models.CASCADE ,related_name='optom')
    product = models.CharField(max_length=200)
    price = models.DecimalField(decimal_places=0,max_digits=12)
    product_count = models.PositiveIntegerField()
    valyuta =models.CharField(choices=MONEY_CHOICES,max_length=50, default='uzs')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.client.full_name} - {self.product}"

class OptomPayment(models.Model):
    MONEY_CHOICES=[
        ('uzs',"So'm"),
        ('usd',"Dollar"),
    ]
    client = models.ForeignKey(OptomClient, on_delete=models.CASCADE, related_name='optom_pay')
    optom_pay = models.PositiveIntegerField(default=0)
    valyuta =models.CharField(choices=MONEY_CHOICES,max_length=50, default='uzs')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.client.full_name

class OldiBerdiClient(models.Model):
    full_name = models.CharField(max_length=150)
    description = models.CharField(max_length=150)

    def __str__(self):
        return self.full_name

class OldiBerdiProduct(models.Model):
    MONEY_CHOICES=[
        ('uzs',"So'm"),
        ('usd',"Dollar"),
    ]
    TYPE_CHOICES=[
        ('oldim',"Oldim"),
        ('berdim',"Berdim"),
    ]
    client = models.ForeignKey(OldiBerdiClient, on_delete=models.CASCADE ,related_name='oldi_berdi')
    product = models.CharField(max_length=250)
    product_count = models.PositiveIntegerField()
    price = models.DecimalField(decimal_places=0,max_digits=12)
    valyuta =models.CharField(choices=MONEY_CHOICES,max_length=50, default='uzs')
    type =models.CharField(choices=TYPE_CHOICES,max_length=50, default='uzs')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.client.full_name} - {self.product}"




