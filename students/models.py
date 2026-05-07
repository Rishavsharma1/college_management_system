from django.db import models
from accounts.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, unique=True)
    semester = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.roll_number} - {self.user.username}"