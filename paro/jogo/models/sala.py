from django.db import models

STATUS = [
    ('N', "Não iniciada"),
    ('E', "Em andamento"),
    ('F', "Finalizada")
]

class Sala(models.Model):
    codigo = models.IntegerField(unique=True)
    qtd_rodadas = models.IntegerField()
    jogadores = models.ManyToManyField('Jogador', related_name='salas')
    categorias = models.ManyToManyField('Categoria', related_name='salas_cat')
    ativada = models.BooleanField(default=True)
    status = models.CharField(max_length=1, choices=STATUS, default='N')