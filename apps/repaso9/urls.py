from django.urls import path

from . import views

urlpatterns = [
    path("spanish/", views.spanish_authors, name="repaso9_spanish"),
]
