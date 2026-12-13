from django.db import models
from django.core.exceptions import ValidationError

class Jogador(models.Model):
    nome = models.CharField(max_length=20)
    pontuacao_total = models.IntegerField(null=True)
    organizador = models.OneToOneField('auth_app.Organizador', on_delete=models.CASCADE, null=True, blank=True, related_name='jogadores')

    def clean(self):
        erros = {}
        if not self.nome:
            erros['nome'] = ["Nome obrigatório"]
        if erros:
            raise ValidationError(erros)