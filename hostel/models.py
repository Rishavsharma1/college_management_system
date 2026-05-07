from django.db import models


class Hostel(models.Model):

    student_name = models.CharField(max_length=200)

    room_number = models.CharField(max_length=20)

    block = models.CharField(max_length=100)

    fee_status = models.CharField(
        max_length=20,
        choices=[
            ('Paid', 'Paid'),
            ('Pending', 'Pending')
        ]
    )

    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):

        return self.student_name