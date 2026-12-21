from django.db import models


# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(default=True)
    synopsis = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.title
