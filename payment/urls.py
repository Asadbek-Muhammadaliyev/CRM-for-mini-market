from django.urls import path
from .views import *

urlpatterns = [
    path('payment/<int:pk>',payment,name='payment'),
    path('payment/muddatli/<int:pk>',payment_muddatli,name='payment_muddatli'),
    path('payment/delete/<int:pk>',delete_pay,name='delete_pay'),
    path('payment/delete/muddatli/<int:pk>',delete_pay_muddatli,name='delete_pay_muddatli')
]