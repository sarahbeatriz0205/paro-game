from django.db import models

class Categoria(models.Models):
    nome = models.CharField(max_lenght=100)