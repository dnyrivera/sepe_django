from django.contrib import admin

from .models import Book, BookSuggestion


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "price", "available")
    list_filter = ("available",)
    search_fields = ("title",)


@admin.register(BookSuggestion)
class BookSuggestionAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "year", "created_at")
    list_filter = ("year",)
    search_fields = ("title",)
