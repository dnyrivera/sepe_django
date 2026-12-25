from datetime import date

from django import forms

from .models import Book, BookSuggestion


class BookSuggestionForm(forms.ModelForm):
    confirm_email = forms.EmailField(
        label="Confirm e-mail",
        required=False,
    )

    class Meta:
        model = BookSuggestion
        fields = ["title", "author", "year", "email", "confirm_email", "comment"]
        labels = {
            "title": "Title of Book",
            "author": "Author of Book",
            "year": "Year of Book",
            "email": "Your Email (optional)",
            "comment": "Your Comments (optional)",
        }

    def clean_title(self):
        title = self.cleaned_data["title"]
        if Book.objects.filter(title__iexact=title).exists():
            raise forms.ValidationError("This book is already in the catalog.")
        return title

    def clean_year(self):
        year = self.cleaned_data["year"]
        if year > date.today().year:
            raise forms.ValidationError("Year cannot be in the future")
        return year

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        confirm = cleaned_data.get("confirm_email")

        if email and email != confirm:
            raise forms.ValidationError("Email addresses don't match")

        return cleaned_data
