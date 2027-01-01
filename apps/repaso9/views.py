from django.shortcuts import render

from apps.catalog.models import Author


def spanish_authors(request):
    authors = Author.objects.filter(nationality="Spanish")
    return render(request, "repaso9/spanish_authors.html", {"authors": authors})
