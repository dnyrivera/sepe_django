from django.test import TestCase

from .forms import BookSuggestionForm


# Create your tests here.
class BookSuggestionFormTests(TestCase):
    def test_confirm_email_without_email_is_rejected(self):
        form = BookSuggestionForm(
            {
                "title": "Test Book",
                "author": "Test Author",
                "year": 2000,
                "email": "",
                "confirm_email": "test@test.es",
            }
        )
        self.assertFalse(form.is_valid())
