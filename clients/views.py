from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .form import *
from contracts.models import *

@login_required
# birlik kategoriyasiga mijoz yaratish
def create_client_bir(request , category=None):
    clients = Clients.objects.filter(category=category)
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            if category:
                client.category = category
            client.save()
            return redirect('birlik')
    else:
        form = ClientForm()
    context = {
        'form':form,
        'clients':clients.only('id','full_name').order_by('-id')[:10],
        'category':category,
    }
    return render(request,'clients/bir.html',context)

# muddatli kategoriyasiga mijoz yaratish
@login_required
def create_client_muddatli(request, category=None):
    clients = Clients.objects.filter(category=category)
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            if category :
                client.category = category
            client.save()
            return redirect('muddatli')
    else:
        form = ClientForm()
    context = {
        'form':form,
        'clients':clients.only('id','full_name').order_by('-id')[:10],
        'category':category,
    }
    return render(request,'clients/muddatli.html',context)

# xarbiy kategoriyasiga mijoz yaratish
@login_required
def create_client_xarbiy(request, category=None):
    clients = Clients.objects.filter(category=category)
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            if category :
                client.category = category
            client.save()
            return redirect('xarbiy')
    else:
        form = ClientForm()
    context = {
        'form':form,
        'clients':clients.only('id','full_name').order_by('-id')[:10],
        'category':category,
    }
    return render(request,'clients/xarbiy.html',context)


@login_required
def client_all(request):
    search = request.GET.get('search', '')

    clients = Clients.objects.all()

    if search:
        clients = clients.filter(
            Q(full_name__icontains=search) |
            Q(phone_number1__icontains=search) |
            Q(address__icontains=search) |
            Q(category__icontains=search)
        )

    context = {
        "clients": clients
    }

    return render(request, 'clients/clients_all.html', context)

@login_required
def client_detail(request,pk):
    client_info = get_object_or_404(Clients,pk=pk)
    context = {
        'client_info':client_info
    }
    return render(request,'clients/client_detail.html',context)

# qora ro'yxat list , add , delete
@login_required
def blacklist_clients(request):
    clients = Clients.objects.filter(is_blacklisted=True)

    context = {
        'clients': clients
    }

    return render(request, 'clients/blacklist.html', context)

@login_required
def add_blacklist(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)
    client = contract.client

    if request.method == 'POST':
        reason = request.POST.get('reason')

        client.is_blacklisted = True
        client.blacklist_reason = reason
        client.save()

    return redirect('contract_detail', pk=contract.pk)

@login_required
def remove_blacklist(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)
    client = contract.client

    client.is_blacklisted = False
    client.blacklist_reason = ''
    client.save()

    return redirect('contract_detail', pk=contract.pk)

@login_required
def remove_blacklist_client(request, pk):
    client = get_object_or_404(Clients, pk=pk)

    client.is_blacklisted = False
    client.blacklist_reason = ''
    client.save()

    return redirect('blacklist')
