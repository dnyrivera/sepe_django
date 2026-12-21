from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookSuggestionForm
from .models import Book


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


def thanks(request):
    return render(request, "catalog/thanks.html")
