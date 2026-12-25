from datetime import date

from django import forms

from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["name", "book_title", "date"]
        labels = {
            "name": "Your Name",
            "book_title": "Book Title",
            "date": "Reservation Date",
        }
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_date(self):
        reservation_date = self.cleaned_data["date"]
        if reservation_date < date.today():
            raise forms.ValidationError("Reservation date cannot be in the past.")
        return reservation_date
