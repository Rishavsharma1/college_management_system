from django.shortcuts import render, redirect

from .models import Fee
from .forms import FeeForm


def fee_list(request):

    fees = Fee.objects.all().order_by('-date')

    return render(request, 'fees/list.html', {
        'fees': fees
    })


def fee_add(request):

    form = FeeForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/fees/')

    return render(request, 'fees/form.html', {
        'form': form
    })