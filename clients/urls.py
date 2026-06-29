from django.urls import path
from .views import *
urlpatterns = [
    path('birlik/',create_client_bir,{'category':'birlik'},name='birlik'),
    path('muddatli/',create_client_muddatli,{'category':'muddatli'},name='muddatli'),
    path('xarbiy/',create_client_xarbiy,{'category':'xarbiy'},name='xarbiy'),
    # path('list/<str:category>/',client_list,name='client_list'),
    path('client_all/',client_all,name='client_all'),
    path('blacklist/',blacklist_clients,name='blacklist'),
    path('blacklist/add/<int:pk>/', add_blacklist, name='add_blacklist'),
    path('blacklist/remove/<int:pk>/', remove_blacklist, name='remove_blacklist'),
    path('blacklist/remove/client/<int:pk>/', remove_blacklist_client, name='remove_blacklist_client'),
    path('client_detail/<int:pk>/',client_detail,name='client_detail'),
]