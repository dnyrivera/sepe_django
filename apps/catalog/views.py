from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render

from .datos import LIBROS
from .forms import BookSuggestionForm


# Create your views here.
def home(request):
    return render(request, "catalog/home.html", {"books": LIBROS})


def book_list(request):
    return render(request, "catalog/book_list.html", {"books": LIBROS})


def available_books(request):
    text = "<h1> Available Books </h1><ul>"
    for book in LIBROS:
        if book["disponible"]:
            text += f"<li>{book['titulo']}</li>"
    text += "</ul>"
    return HttpResponse(text)


def book_suggestion(request):
    if request.method == "POST":
        form = BookSuggestionForm(request.POST)
        if form.is_valid():
            return redirect("thanks")
    else:
        form = BookSuggestionForm()
    return render(request, "catalog/suggest.html", {"form": form})


def book_detail(request, pk):
    for book in LIBROS:
        if book["id"] == pk:
            return render(
                request,
                "catalog/book_detail.html",
                {"book": book},
            )
    raise Http404("Book not found")


def thanks(request):
    return render(request, "catalog/thanks.html")
