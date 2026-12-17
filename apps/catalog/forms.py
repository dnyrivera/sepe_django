from django import forms


class BookSuggestionForm(forms.Form):
    title = forms.CharField(label="Title", max_length=200)
    author = forms.CharField(label="Author", max_length=100)
    year = forms.IntegerField(label="Publish Year")
    email = forms.EmailField(label="Email (Optional)", required=False)
    comments = forms.CharField(
        label="Comments (Optional)", widget=forms.Textarea, required=False
    )
