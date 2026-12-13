from django.db import models
from categoria import Categoria
from rodada import Rodada
from jogador import Jogador

class Resposta(models.Model):
    id_jogador = models.ForeignKey(Jogador, on_delete=models.PROTECT)
    id_rodada = models.ForeignKey(Rodada, on_delete=models.PROTECT)
    id_categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    resposta = models.TextField(null=True)
    pontuacao = models.IntegerField()
    