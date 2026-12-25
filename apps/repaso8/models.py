from django.db import models

# Create your models here.


class Reservation(models.Model):
    name = models.CharField(max_length=100)
    book_title = models.CharField(max_length=200)
    date = models.DateField()

    def __str__(self) -> str:
        return f"{self.name} - {self.book_title} ({self.date})"
