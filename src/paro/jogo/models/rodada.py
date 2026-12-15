from django.db import models
from .sala import Sala
from .categoria import Categoria
from .placar import Placar
from django.core.validators import MaxValueValidator, MinValueValidator

class Rodada(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, related_name='rodadas')
    tempo = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(40)])
    letra = models.CharField(max_length=1)
    num_rodada = models.IntegerField()
    finalizada = models.BooleanField(default=False)
    categoria = models.OneToOneField(Categoria, on_delete=models.PROTECT, related_name='rodadas_cat')
    placar = models.OneToOneField(Placar, on_delete=models.CASCADE, related_name='rodadas_placar', null=True)