from django.shortcuts import render, redirect
from .models import Attendance
from students.models import Student
from datetime import date


def attendance_list(request):
    attendance = Attendance.objects.all().order_by('-date')
    return render(request, 'attendance/list.html', {
        'attendance': attendance
    })


def mark_attendance(request):

    students = Student.objects.all()

    if request.method == 'POST':

        # Delete old today's attendance
        Attendance.objects.filter(date=date.today()).delete()

        for student in students:

            status = request.POST.get(f"status_{student.id}")

            Attendance.objects.create(
                student=student,
                date=date.today(),
                status=True if status == 'on' else False
            )

        return redirect('/attendance/')

    return render(request, 'attendance/mark.html', {
        'students': students
    })