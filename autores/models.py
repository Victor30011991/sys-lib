from django.contrib.auth.models import AbstractUser
from django.db import models

class Autor(AbstractUser):
    # Campors extras
    telefone = models.CharField(max_length=20, blank= True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)
    # Exemplo: tipo de usuário
    TIPO_USUARIO = (
        ('admin', 'Administrador'), 
        ('cliente', 'Cliente'),
        ('funcionario', 'Funcionario'),
        ('autor', 'Autor'),
    )
    tipo_usuario = models.CharField(
        max_length=20,
        choices=TIPO_USUARIO,
        default='cliente'
    
    )
    def __str__(self):
        return self.username
    
