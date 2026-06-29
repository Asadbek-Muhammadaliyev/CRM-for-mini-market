from django.db import models


class Payment(models.Model):
    contract = models.ForeignKey('contracts.Contracts',on_delete=models.CASCADE ,related_name='payments')
    pay = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return  f"{self.contract.client.full_name} - {self.created_at}"

