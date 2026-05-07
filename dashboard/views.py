from django.shortcuts import render

from students.models import Student
from faculty.models import Faculty
from library.models import Book
from hostel.models import Hostel
from notices.models import Notice


def dashboard(request):

    total_students = Student.objects.count()

    total_faculty = Faculty.objects.count()

    total_books = Book.objects.count()

    total_hostel = Hostel.objects.count()

    total_notices = Notice.objects.count()

    return render(
        request,
        'dashboard/dashboard.html',
        {

            'total_students': total_students,

            'total_faculty': total_faculty,

            'total_books': total_books,

            'total_hostel': total_hostel,

            'total_notices': total_notices,

        }
    )