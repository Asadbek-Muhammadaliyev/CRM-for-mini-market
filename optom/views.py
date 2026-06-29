from django.contrib.auth.decorators import login_required
from django.db.models import Q, CharField
from django.db.models.functions import Cast
from django.shortcuts import render, redirect, get_object_or_404
from .models import  *
from .form import *
@login_required
def create_client_optom(request):
    clients = OptomClient.objects.all()
    if request.method == 'POST':
        form = OptomClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('optom')
        else:
            print(form.errors)
    else:
        form = OptomClientForm()
    context = {
        'form':form,
        'clients':clients
    }
    return render(request,'optom/optom.html',context)

@login_required
def search_optom(request):
    word = request.GET.get('q')
    client = OptomClient.objects.all()
    if word:
        client = client.filter(
            Q(full_name__icontains=word)|
            Q(description__icontains=word))
    context = {
        'clients':client
    }
    return render(request,'optom/optom.html',context)

@login_required
def optom_detail(request,pk):
    client = get_object_or_404(OptomClient,pk=pk)
    word = request.GET.get('q')
    products = OptomProduct.objects.filter(client=client)
    if word:

        products = products.annotate(
            price_str=Cast('price', CharField())
        )

        filters = Q(product__icontains=word)


        filters |= Q(price_str__icontains=word)


        valyuta_map = {
            "so'm": "uzs",
            "som": "uzs",
            "sum": "uzs",
            "uzs": "uzs",
            "dollar": "usd",
            "dol": "usd",
            "usd": "usd",
        }

        if word.lower() in valyuta_map:
            filters |= Q(valyuta=valyuta_map[word.lower()])
        products = products.filter(filters)
    if request.method == 'POST':
        form = OptomProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.client = client
            product.save()
            return redirect('optom_detail',pk=client.pk)
        else:
            print(form.errors)
    else:
        form = OptomProductForm()
    context = {
        'form':form,
        'products':products.order_by('-id'),
        'client':client,
    }
    return render(request,'optom/optom_detail.html',context)

@login_required
def delete_optom_product(request,client_pk,product_pk):
    client = get_object_or_404(OptomClient,pk=client_pk)
    product = get_object_or_404(OptomProduct,pk=product_pk , client=client)
    if request.method == 'POST':
        product.delete()
        return redirect('optom_detail',pk=client.pk)
    context = {
        'client':client
    }
    return render(request,'optom/optom_detail.html',context)

@login_required
def optom_payment(request, pk):
    client = get_object_or_404(OptomClient, pk=pk)
    payments = client.optom_pay.all().order_by('-id')

    if request.method == "POST":
        pay = int(request.POST.get("pay"))
        valyuta = request.POST.get("valyuta")
        if valyuta == "uzs":
            if pay > client.uzs_debt:
                return render(request, "optom/optom_payment.html", {
                    "client": client,
                    "payments": payments,
                    "error": "So'm to'lovi qarzdan katta bo'lishi mumkin emas"
                })

        elif valyuta == "usd":
            if pay > client.usd_debt:
                return render(request, "optom/optom_payment.html", {
                    "client": client,
                    "payments": payments,
                    "error": "Dollar to'lovi qarzdan katta bo'lishi mumkin emas"
                })

        OptomPayment.objects.create(
            client=client,
            optom_pay=pay,
            valyuta=valyuta
        )

        return redirect('optom_payment', pk=client.pk)



    context = {
        "client": client,
        "payments": payments,
    }
    return render(request, "optom/optom_payment.html", context)

@login_required
def delete_optom_payment(request, pk):
    payment = get_object_or_404(OptomPayment, pk=pk)
    client_id = payment.client.pk

    if request.method == "POST":
        payment.delete()
        return redirect('optom_payment', pk=client_id)
    context = {
        'payment':payment
    }

    return render(request, "optom/delete_confirm.html", context)

@login_required
def create_client_oldi_berdi(request):
    clients = OldiBerdiClient.objects.all()
    if request.method == 'POST':
        form = OldiBerdiClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('oldi_berdi')
        else:
            print(form.errors)
    else:
        form = OldiBerdiClientForm()
    context = {
        'form':form,
        'clients':clients
    }
    return render(request,'optom/oldi_berdi.html',context)

@login_required
def search_oldi_berdi(request):
    word = request.GET.get('q')
    client = OldiBerdiClient.objects.all()
    if word:
        client = client.filter(
            Q(full_name__icontains=word)|
            Q(description__icontains=word))
    context = {
        'clients':client
    }
    return render(request,'optom/oldi_berdi.html',context)

@login_required
def oldi_berdi_detail(request,pk):
    client = get_object_or_404(OldiBerdiClient,pk=pk)
    word = request.GET.get('q')
    products = OldiBerdiProduct.objects.filter(client=client)
    if word:

        products = products.annotate(
            price_str=Cast('price', CharField())
        )

        filters = Q(product__icontains=word)


        filters |= Q(price_str__icontains=word)


        type_action = {
            "oldim": "oldim",
            "ol": "oldim",
            "o": "oldim",
            "berdim": "berdim",
            "ber": "berdim",
            "be": "berdim",
            "berd": "berdim",
        }

        if word.lower() in type_action:
            filters |= Q(valyuta=type_action[word.lower()])
        products = products.filter(filters)
    if request.method == 'POST':
        form = OldiBerdiProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.client = client
            product.save()
            return redirect('oldi_berdi_detail',pk=client.pk)
        else:
            print(form.errors)
    else:
        form = OldiBerdiProductForm()
    context = {
        'form':form,
        'products':products.order_by('-id'),
        'client':client,
    }
    return render(request,'optom/oldi_berdi_detail.html',context)

@login_required
def delete_oldi_berdi_product(request,client_pk,product_pk):
    client = get_object_or_404(OldiBerdiClient,pk=client_pk)
    product = get_object_or_404(OldiBerdiProduct,pk=product_pk , client=client)
    if request.method == 'POST':
        product.delete()
        return redirect('oldi_berdi_detail',pk=client.pk)
    context = {
        'client':client
    }
    return render(request,'optom/oldi_berdi_detail.html',context)






