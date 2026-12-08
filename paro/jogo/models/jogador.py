from django.db import models

class Jogador(models.Models):
    auth_id = models.IntegerField(primary_key=True) # vai guardar o id vindo do auth, e aqui vai ser primary key
    nome = models.CharField(max_lenght=20)
    pontuacao_total = models.IntegerField()
    identifica_organizador = models.BooleanField()
    