from django.shortcuts import render

from apps.catalog.datos import LIBROS


def clasicos(request):
    clasicos = []

    for libro in LIBROS:
        if libro["anio"] < 1900:
            clasicos.append(libro)
    return render(request, "repaso4/clasicos.html", {"libros": clasicos})
