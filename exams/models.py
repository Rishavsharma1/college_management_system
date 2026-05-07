from django.db import models
from students.models import Student


class Exam(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    subject = models.CharField(max_length=100)

    marks = models.IntegerField()

    exam_date = models.DateField()

    def __str__(self):
        return f"{self.student} - {self.subject}"