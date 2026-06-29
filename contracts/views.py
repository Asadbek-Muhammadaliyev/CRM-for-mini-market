from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .form import *
from clients.form import ClientForm
from dateutil.relativedelta import relativedelta
from django.utils import timezone
from datetime import date
from django.db import transaction
from django.core.paginator import Paginator



def _create_contract(request, template, redirect_url, force_category=None):

    form = ContractsForm(request.POST or None, request.FILES or None)

    if request.method == 'POST':

        client_id = request.POST.get('client')

        if client_id:

            # 🔥 OPTIMIZED QUERY (FAST)
            client = Clients.objects.only('id', 'category').get(id=client_id)

            if form.is_valid():

                contract = form.save(commit=False)
                contract.client = client

                contract.category = (
                    force_category if force_category
                    else client.category.strip().lower()
                )

                contract.save()

                return redirect(redirect_url)

    return render(request, template, {'form': form})


@login_required
def create_contract(request):
    return _create_contract(
        request,
        'clients/bir.html',
        'contract_list'
    )


@login_required
def create_contract_muddatli(request):
    return _create_contract(
        request,
        'clients/muddatli.html',
        'contract_list',
        force_category='muddatli'
    )


@login_required
def create_contract_xarbiy(request):
    return _create_contract(
        request,
        'clients/xarbiy.html',
        'contract_list',
        force_category='xarbiy'
    )

@login_required
def contract_list(request):

    contracts = Contracts.objects.select_related('client').all().order_by('-id')

    word = request.GET.get('q')
    date = request.GET.get('date')
    category = request.GET.get('category')

    if word:
        contracts = contracts.filter(
            Q(client__phone_number1__icontains=word) |
            Q(client__phone_number2__icontains=word) |
            Q(client__full_name__icontains=word) |
            Q(description__icontains=word) |
            Q(product__icontains=word)
        )

    if date:
        contracts = contracts.filter(created_at=date)

    if category:
        contracts = contracts.filter(category=category)


    paginator = Paginator(contracts, 40)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "contracts": page_obj,
        "page_obj": page_obj,
    }

    return render(request, 'contracts/shartnomapanel.html', context)
@login_required
def contract_detail(request,pk):
    contract = Contracts.objects.get(pk=pk)
    custom_graph = CustomPayment.objects.filter(contract=contract)

    context = {
        "contract":contract,
        "custom_graph":custom_graph
    }
    return render(request,"contracts/contract_detail.html",context)

@login_required
def edit_form(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)
    client = contract.client

    if request.method == 'POST':
        form = ContractsForm(request.POST, request.FILES, instance=contract)
        client_form = ClientForm(request.POST, instance=client)

        if form.is_valid() and client_form.is_valid():
            month = form.cleaned_data.get('month')
            cat = (contract.category or "").strip().lower()

            with transaction.atomic():

                contract = form.save(commit=False)

                # ✅ BIRLIK
                if cat == 'birlik':
                    contract.save(recalc=True)

                # ✅ MUDDATLI / XARBIY
                else:
                    if month and 1 <= month <= 12:
                        contract.save(recalc=True)
                    else:
                        form.add_error('month', "Oy 1 dan 12 gacha bo'lishi kerak")
                        return render(request, 'contracts/editform.html', {
                            'form': form,
                            'contract': contract,
                            'client_form': client_form,
                        })

                # ✅ CLIENT
                client = client_form.save(commit=False)
                client.save()

            return redirect('contract_detail', pk=contract.pk)

    else:
        form = ContractsForm(instance=contract)
        client_form = ClientForm(instance=client)

    return render(request, 'contracts/editform.html', {
        'form': form,
        'contract': contract,
        'client_form': client_form,
    })

@login_required
def edit_description(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)

    if request.method == "POST":
        form = ContractDescriptionForm(request.POST, instance=contract)
        if form.is_valid():
            form.save()
            return redirect("contract_debtors")
    else:
        form = ContractDescriptionForm(instance=contract)

    return render(request, "contracts/edit_description.html", {"form": form})



@login_required
def delete_contract(request,pk):
    contract = get_object_or_404(Contracts,pk=pk)
    if request.method == 'POST':
        if contract.debt == 0:
            contract.delete()
            return redirect('contract_list')
    context = {
        'contract':contract
    }
    return render(request,'contracts/shartnomapanel.html',context)

def contract_schedule(contract):
    schedule = []

    start_date = contract.created_at

    for i in range(int(contract.month)):
        payment_date = start_date + relativedelta(months=i)

        schedule.append({
            "month": i + 1,
            "date": payment_date,
            "amount": contract.month_pay
        })
    return schedule
@login_required
def contract_graphic(requets,pk):
    contract = get_object_or_404(Contracts,pk=pk)
    schedule = contract_schedule(contract)
    context = {
        'contract':contract,
        'schedule':schedule,
    }
    return render(requets,'contracts/contract_graphic.html',context)

@login_required
def contract_debtors(request):

    today = timezone.now().date()

    q = request.GET.get('q')
    start = request.GET.get('start_date')
    end = request.GET.get('end_date')
    category = request.GET.get('category')

    contracts = Contracts.objects.select_related('client').annotate(
        total_paid=Sum('payments__pay')
    )

    # ================= FILTER =================
    if q:
        contracts = contracts.filter(
            Q(client__phone_number1__icontains=q) |
            Q(client__phone_number2__icontains=q) |
            Q(client__full_name__icontains=q) |
            Q(description__icontains=q) |
            Q(product__icontains=q)
        )

    if category:
        contracts = contracts.filter(category__iexact=category)

    debtors = []

    # ================= LOGIKA (UNCHANGED) =================
    for contract in contracts:

        cat = (contract.category or "").strip().lower()
        total_paid = contract.total_paid or 0

        # -------- BIRLIK --------
        if cat == 'birlik':
            if contract.debt > 0:
                contract.current_debt = contract.debt
                contract.paid = total_paid
                contract.expected = 0
                contract.due_date = contract.created_at
                debtors.append(contract)

        # -------- MUDDATLI / XARBIY --------
        elif cat in ['muddatli', 'xarbiy']:

            total = contract.original_debt or 0
            month = contract.month or 1

            if total <= 0:
                continue

            monthly = total / month

            passed = (
                (today.year - contract.created_at.year) * 12 +
                (today.month - contract.created_at.month)
            ) + 1

            passed = max(1, min(passed, month))

            expected = monthly * passed

            if total_paid >= expected:
                continue

            remaining = expected - total_paid

            contract.current_debt = int(remaining)
            contract.paid = total_paid
            contract.expected = int(expected)
            contract.monthly_payment = contract.month_pay
            contract.due_date = contract.created_at + relativedelta(months=passed - 1)

            debtors.append(contract)

    # ================= DATE FILTER =================
    if start:
        start = date.fromisoformat(start)
        debtors = [c for c in debtors if c.due_date and c.due_date >= start]

    if end:
        end = date.fromisoformat(end)
        debtors = [c for c in debtors if c.due_date and c.due_date <= end]

    # ================= PAGINATION =================
    paginator = Paginator(debtors, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'contracts/qarzdorlar.html', {
        'contracts': page_obj,
        'page_obj': page_obj,
    })


@login_required
def custom_graphic(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)

    if not CustomPayment.objects.filter(contract=contract).exists():
        schedule = contract_schedule(contract)

        for item in schedule:
            CustomPayment.objects.create(
                contract=contract,
                date=item['date']
            )

    payments = CustomPayment.objects.filter(contract=contract)

    if request.method == 'POST':


        for p in payments:
            value = request.POST.get(f'amount_{p.id}')

            if not value or value.strip() == '':
                context = {
                    'contract': contract,
                    'payments': payments,
                    'error': "Barcha summalarni to‘ldiring!"
                }
                return render(request, 'contracts/custom_graphic.html', context)


        for p in payments:
            value = request.POST.get(f'amount_{p.id}')
            p.amount = float(value)
            p.save()

        return redirect('custom_graphic', pk=pk)

    context = {
        'contract': contract,
        'payments': payments
    }

    return render(request, 'contracts/custom_graphic.html', context)



