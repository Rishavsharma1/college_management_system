from django.shortcuts import render, redirect, get_object_or_404

from .models import Faculty
from .forms import FacultyForm


def faculty_list(request):

    faculty = Faculty.objects.all()

    return render(request, 'faculty/list.html', {
        'faculty': faculty
    })


def faculty_add(request):

    form = FacultyForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/faculty/')

    return render(request, 'faculty/form.html', {
        'form': form
    })


def faculty_edit(request, pk):

    faculty = get_object_or_404(Faculty, pk=pk)

    form = FacultyForm(
        request.POST or None,
        instance=faculty
    )

    if form.is_valid():

        form.save()

        return redirect('/faculty/')

    return render(request, 'faculty/form.html', {
        'form': form
    })


def faculty_delete(request, pk):

    faculty = get_object_or_404(Faculty, pk=pk)

    if request.method == 'POST':

        faculty.delete()

        return redirect('/faculty/')

    return render(request, 'faculty/delete.html', {
        'faculty': faculty
    })