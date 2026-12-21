from django.urls import path

from . import views

urlpatterns = [path("calculadora/", views.calculadora, name="repaso5_calculadora")]
