from django.urls import path

from . import views

urlpatterns = [
    path("", views.repaso, name="repaso3"),
    path("gracias/", views.gracias_repaso, name="repaso3_gracias"),
]
