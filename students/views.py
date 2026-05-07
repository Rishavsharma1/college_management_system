from django.shortcuts import render, redirect, get_object_or_404

from django.http import HttpResponse

from reportlab.pdfgen import canvas

from .models import Student

from .forms import StudentForm


def student_list(request):

    query = request.GET.get('q')

    students = Student.objects.all()

    if query:

        students = students.filter(
            user__username__icontains=query
        )

    return render(
        request,
        'students/list.html',
        {
            'students': students
        }
    )


def add_student(request):

    form = StudentForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/students/')

    return render(
        request,
        'students/form.html',
        {'form': form}
    )


def edit_student(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    form = StudentForm(
        request.POST or None,
        instance=student
    )

    if form.is_valid():

        form.save()

        return redirect('/students/')

    return render(
        request,
        'students/form.html',
        {'form': form}
    )


def delete_student(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    student.delete()

    return redirect('/students/')


def export_students_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="students.pdf"'

    p = canvas.Canvas(response)

    p.setFont(
        "Helvetica-Bold",
        16
    )

    p.drawString(
        200,
        800,
        "Students Report"
    )

    y = 750

    students = Student.objects.all()

    p.setFont(
        "Helvetica",
        12
    )

    for student in students:

        text = (
            f"Username: {student.user.username} | "
            f"Roll No: {student.roll_number} | "
            f"Semester: {student.semester}"
        )

        p.drawString(
            50,
            y,
            text
        )

        y -= 30

    p.showPage()

    p.save()

    return response