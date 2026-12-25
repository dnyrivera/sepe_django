from django.urls import path

from . import views

urlpatterns = [
    path("", views.reserve_book, name="repaso8_reserve"),
    path("confirmed/", views.reservation_confirmed, name="repaso8_confirmed"),
]
