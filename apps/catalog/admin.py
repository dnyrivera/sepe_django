from django.contrib import admin

from .models import Author, Book, BookSuggestion


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "nationality")
    list_filter = ("nationality",)
    search_fields = ("name",)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "author", "price", "available")
    list_filter = ("available",)
    search_fields = ("title",)


@admin.register(BookSuggestion)
class BookSuggestionAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "year", "created_at")
    list_filter = ("year",)
    search_fields = ("title",)
