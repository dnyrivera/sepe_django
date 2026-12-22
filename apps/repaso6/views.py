from django.shortcuts import render

from apps.catalog.models import Book


# Create your views here.
def availables(request):
    books = Book.objects.filter(available=True).order_by("title")
    return render(request, "repaso6/availables.html", {"books": books})
