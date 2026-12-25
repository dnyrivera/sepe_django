import time

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookSuggestionForm
from .models import Author, Book


# Create your views here.
def home(request):
    books = Book.objects.all()
    return render(request, "catalog/home.html", {"books": books})


def book_list(request):
    books = Book.objects.all()
    return render(request, "catalog/book_list.html", {"books": books})


def available_books(request):
    books = Book.objects.filter(available=True)
    return render(request, "catalog/book_list.html", {"books": books})


def book_suggestion(request):
    if request.method == "POST":
        form = BookSuggestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("thanks")
    else:
        form = BookSuggestionForm()
    return render(request, "catalog/suggest.html", {"form": form})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(
        request,
        "catalog/book_detail.html",
        {"book": book},
    )


def api_books(request):
    time.sleep(0.75)
    q = request.GET.get("q", "")
    books = Book.objects.filter(title__icontains=q)
    data = []

    for book in books:
        data.append(
            {
                "id": book.pk,
                "title": book.title,
                "year": book.year,
                "price": float(book.price),
                "available": book.available,
            }
        )
    return JsonResponse({"books": data})


def thanks(request):
    return render(request, "catalog/thanks.html")


def author_list(request):
    authors = Author.objects.all()
    return render(request, "catalog/author_list.html", {"authors": authors})


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    return render(request, "catalog/author_detail.html", {"author": author})
