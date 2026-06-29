from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from django.db.models import Sum

from contracts.models import Contracts
from .models import Payment
from .form import PaymentForm


# =========================
#  BIRLIK PAYMENT (SAFE)
# =========================
@login_required
def payment(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)

    payments = Payment.objects.filter(contract=contract)
    total_pay = payments.aggregate(total=Sum('pay'))['total'] or 0

    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            new_pay = form.save(commit=False)

            try:
                with transaction.atomic():
                    #  LOCK
                    contract = Contracts.objects.select_for_update().get(pk=pk)

                    if new_pay.pay <= contract.debt:
                        contract.debt -= new_pay.pay
                        contract.save()

                        new_pay.contract = contract
                        new_pay.save()

                        return redirect('payment', pk=pk)
                    else:
                        form.add_error(None, "To'lov qarzdan katta bo'lmasligi kerak")

            except Exception as e:
                form.add_error(None, "Xatolik yuz berdi, qaytadan urinib ko‘ring")

    else:
        form = PaymentForm()

    context = {
        'form': form,
        'contract': contract,
        'payments': payments.order_by('-id'),
        'total_pay': total_pay,
    }

    return render(request, 'payment/payment.html', context)


# =========================
# DELETE BIRLIK
# =========================
@login_required
def delete_pay(request, pk):
    pay = get_object_or_404(Payment, pk=pk)

    if request.method == 'POST':
        try:
            with transaction.atomic():
                contract = Contracts.objects.select_for_update().get(pk=pay.contract.pk)

                contract.debt += pay.pay
                contract.save()

                pay.delete()

        except Exception:
            pass

    return redirect('payment', pk=pay.contract.pk)


# =========================
#  MUDDATLI / XARBIY PAYMENT
# =========================
@login_required
def payment_muddatli(request, pk):
    contract = get_object_or_404(Contracts, pk=pk)

    payments = Payment.objects.filter(contract=contract)
    total_pay = payments.aggregate(total=Sum('pay'))['total'] or 0

    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            new_pay = form.save(commit=False)

            try:
                with transaction.atomic():
                    contract = Contracts.objects.select_for_update().get(pk=pk)

                    if new_pay.pay <= contract.debt:
                        contract.debt -= new_pay.pay
                        contract.save(recalc=False)

                        new_pay.contract = contract
                        new_pay.save()

                        return redirect('payment_muddatli', pk=pk)
                    else:
                        form.add_error(None, "To'lov qarzdan katta bo'lmasligi kerak")

            except Exception:
                form.add_error(None, "Xatolik yuz berdi, qaytadan urinib ko‘ring")

    else:
        form = PaymentForm()

    context = {
        'form': form,
        'contract': contract,
        'payments': payments.order_by('-id'),
        'total_pay': total_pay,
    }

    return render(request, 'payment/muddatli_payment.html', context)


# =========================
#  DELETE MUDDATLI (SAFE)
# =========================
@login_required
def delete_pay_muddatli(request, pk):
    pay = get_object_or_404(Payment, pk=pk)

    if request.method == 'POST':
        try:
            with transaction.atomic():
                contract = Contracts.objects.select_for_update().get(pk=pay.contract.pk)

                contract.debt += pay.pay
                contract.save()

                pay.delete()

        except Exception:
            pass

    return redirect('payment_muddatli', pk=pay.contract.pk)




