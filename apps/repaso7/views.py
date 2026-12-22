import time

from django.http import JsonResponse
from django.shortcuts import render

from apps.catalog.models import Book


# Create your views here.
def classics_page(request):
    return render(request, "repaso7/classics.html")


def api_classics(request):
    time.sleep(0.75)
    books = Book.objects.filter(year__lt=1900)
    data = []

    for book in books:
        data.append(
            {
                "id": book.pk,
                "title": book.title,
            }
        )
    return JsonResponse({"books": data})
