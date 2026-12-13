from django.db import models
from django.contrib.auth.models import AbstractUser
from jogo.models.jogador import Jogador

class Organizador(AbstractUser):
    foto = models.ImageField(upload_to='fotos_perfil/', blank=True, null=True)