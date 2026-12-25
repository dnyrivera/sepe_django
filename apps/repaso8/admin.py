from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("name", "book_title", "date")
    list_filter = ("date",)
    search_fields = (
        "name",
        "book_title",
    )
