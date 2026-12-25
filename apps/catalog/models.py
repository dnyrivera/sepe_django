from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    nationality = models.CharField(max_length=50, blank=True)

    # "Meta" configures non-field options for the Author model.
    # By default, Django uses the singular "author" and plural "authors".
    # This option changes the plural name shown in the admin and other Django UI.
    # class Meta:
    #     verbose_name_plural = 'autores'

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(default=True)
    synopsis = models.TextField(blank=True)

    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="books",
    )

    def __str__(self) -> str:
        return self.title


class BookSuggestion(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    email = models.EmailField(blank=True)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
