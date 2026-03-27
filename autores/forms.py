from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Autor

class AutorCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Autor
        # Adicionamos os campos extras do seu model aos campos padrão do User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'telefone', 'data_nascimento', 'tipo_usuario')
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }

class AutorChangeForm(UserChangeForm):
    class Meta:
        model = Autor
        fields = ('first_name', 'last_name', 'email', 'telefone', 'data_nascimento', 'tipo_usuario')
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }