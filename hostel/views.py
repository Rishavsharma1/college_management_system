from django.shortcuts import render, redirect, get_object_or_404

from .models import Hostel

from .forms import HostelForm


def hostel_list(request):

    query = request.GET.get('q')

    students = Hostel.objects.all()

    if query:

        students = students.filter(student_name__icontains=query)

    return render(
        request,
        'hostel/list.html',
        {'students': students}
    )


def add_hostel(request):

    form = HostelForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/hostel/')

    return render(
        request,
        'hostel/form.html',
        {'form': form}
    )


def edit_hostel(request, pk):

    student = get_object_or_404(Hostel, pk=pk)

    form = HostelForm(
        request.POST or None,
        instance=student
    )

    if form.is_valid():

        form.save()

        return redirect('/hostel/')

    return render(
        request,
        'hostel/form.html',
        {'form': form}
    )


def delete_hostel(request, pk):

    student = get_object_or_404(Hostel, pk=pk)

    student.delete()

    return redirect('/hostel/')