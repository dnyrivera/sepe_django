from django.urls import path

from . import views

urlpatterns = [
    path("availables/", views.availables, name="repaso6_availables"),
]
