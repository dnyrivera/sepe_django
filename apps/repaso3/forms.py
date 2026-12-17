from django import forms


class RepasoForm(forms.Form):
    nombre = forms.CharField(label="Nombre", max_length=200)
    comentario = forms.CharField(label="Comentarios", widget=forms.Textarea)
