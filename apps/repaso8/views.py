from django.shortcuts import redirect, render

from .forms import ReservationForm


def reserve_book(request):
    if request.method == "POST":
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("repaso8_confirmed")
    else:
        form = ReservationForm()
    return render(request, "repaso8/reserve.html", {"form": form})


def reservation_confirmed(request):
    return render(request, "repaso8/confirmed.html")
