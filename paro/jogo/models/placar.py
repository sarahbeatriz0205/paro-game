from django.db import models

class Placar(models.Models):
    pontuacoes = models.JSONField(default=dict) # jogadores sao chaves e pontuacao o valor