from django.urls import path

from . import views

urlpatterns = [
    path("classics/", views.classics_page, name="repaso7_classics"),
    path("api/classics/", views.api_classics, name="repaso7_api_classics"),
]
