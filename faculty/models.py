from django.db import models


class Faculty(models.Model):

    name = models.CharField(max_length=100)

    department = models.CharField(max_length=100)

    specialization = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    joined_date = models.DateField()

    def __str__(self):

        return self.name