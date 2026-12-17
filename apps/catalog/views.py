from django.http import HttpResponse
from django.shortcuts import redirect, render

from .datos import LIBROS
from .forms import BookSuggestionForm


# Create your views here.
def home(request):
    return HttpResponse(f"<h1>Library - {len(LIBROS)} books in the catalog</h1>")


def book_list(request):
    text = "<h1>Catalog</h1><ul>"
    for book in LIBROS:
        text += f"<li>{book['titulo']}</li>"
    text += "</ul>"
    return HttpResponse(text)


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


def thanks(request):
    return render(request, "catalog/thanks.html")
