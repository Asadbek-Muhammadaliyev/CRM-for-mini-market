from django.urls import path
from . import views


urlpatterns = [
    path('contract/create/',views.create_contract,name='create_contract'),
    path('contract/create/muddatli/',views.create_contract_muddatli,name='create_contract_muddatli'),
    path('contract/create/xarbiy/',views.create_contract_xarbiy,name='create_contract_xarbiy'),
    path('contract/list/',views.contract_list,name='contract_list'),
    # path('contract/search/',views.search,name='search'),
    path('contract/detail/<int:pk>/',views.contract_detail,name='contract_detail'),
    path('contract/graphic/<int:pk>/',views.contract_graphic,name='contract_graphic'),
    path('contract/custom/graphic/<int:pk>/',views.custom_graphic,name='custom_graphic'),
    path('contract/edit/<int:pk>/',views.edit_form,name='contract_edit'),
    path('contract/edit_description/<int:pk>/',views.edit_description,name='edit_description'),
    path('contract/delete/<int:pk>/',views.delete_contract,name='delete_contract'),
    path('contract/qarzdorlar/',views.contract_debtors,name='contract_debtors'),
]