from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.book_list, name="book_list"),
    path("books/<int:pk>/", views.book_detail, name="book_detail"),
    path("books/available/", views.available_books, name="available_books"),
    path("suggest/", views.book_suggestion, name="suggest"),
    path("suggest/thanks/", views.thanks, name="thanks"),
    path("api/books/", views.api_books, name="api_books"),
    path("authors/", views.author_list, name="author_list"),
    path("authors/<int:pk>/", views.author_detail, name="author_detail"),
]
