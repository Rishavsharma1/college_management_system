from django.shortcuts import render, redirect, get_object_or_404

from .models import Notice
from .forms import NoticeForm


def notice_list(request):

    notices = Notice.objects.all().order_by('-date')

    return render(request, 'notices/list.html', {
        'notices': notices
    })


def notice_add(request):

    form = NoticeForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/notices/')

    return render(request, 'notices/form.html', {
        'form': form
    })


def notice_edit(request, pk):

    notice = get_object_or_404(Notice, pk=pk)

    form = NoticeForm(
        request.POST or None,
        instance=notice
    )

    if form.is_valid():

        form.save()

        return redirect('/notices/')

    return render(request, 'notices/form.html', {
        'form': form
    })


def notice_delete(request, pk):

    notice = get_object_or_404(Notice, pk=pk)

    if request.method == 'POST':

        notice.delete()

        return redirect('/notices/')

    return render(request, 'notices/delete.html', {
        'notice': notice
    })