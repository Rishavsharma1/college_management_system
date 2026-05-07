from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Exam
from .forms import ExamForm


def exam_list(request):

    exams = Exam.objects.all()

    return render(request, 'exams/list.html', {
        'exams': exams
    })


def exam_create(request):

    form = ExamForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/exams/')

    return render(request, 'exams/form.html', {
        'form': form
    })