
from django.urls import path
from .views import *

urlpatterns = [
    path('optom/',create_client_optom,name='optom'),
    path('optom/search/',search_optom,name='search_optom'),
    path('optom/products/<int:pk>',optom_detail,name='optom_detail'),
    path('optom/payment/<int:pk>',optom_payment,name='optom_payment'),
    path('optom/payment/delete/<int:pk>',delete_optom_payment,name='delete_optom_payment'),
    path('optom/delete/<int:client_pk>/<int:product_pk>/', delete_optom_product, name='delete_optom_product'),
    path('oldi/',create_client_oldi_berdi,name='oldi_berdi'),
    path('oldi/search/',search_oldi_berdi,name='search_oldi_berdi'),
    path('oldi/products/<int:pk>',oldi_berdi_detail,name='oldi_berdi_detail'),
    path('oldi/delete/<int:client_pk>/<int:product_pk>/', delete_oldi_berdi_product, name='delete_oldi_berdi_product'),

]