from django import forms
from .models import Livro


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            "titulo",
            "autor",
            "descricao",
            "data_publicacao",
            "categoria",
        ]
        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Digite o título do livro"
            }),
            "autor": forms.Select(attrs={
                "class": "form-select"
            }),
            "descricao": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Descreva o livro"
            }),
            "data_publicacao": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "categoria": forms.Select(attrs={
                "class": "form-select"
            }),
        }
        labels = {
            "titulo": "Título do Livro",
            "autor": "Autor",
            "descricao": "Descrição",
            "data_publicacao": "Data de Publicação",
            "categoria": "Categoria",
        }