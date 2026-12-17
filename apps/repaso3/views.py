from django.shortcuts import redirect, render

from .forms import RepasoForm


# Create your views here.
def repaso(request):
    if request.method == "POST":
        form = RepasoForm(request.POST)
        if form.is_valid():
            return redirect("repaso3_gracias")
    else:
        form = RepasoForm()
    return render(request, "repaso3/formulario.html", {"form": form})


def gracias_repaso(request):
    return render(request, "repaso3/gracias.html")
