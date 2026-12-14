from rest_framework import serializers
from ..models.resposta import Resposta

class RespostaSerializer(serializers.Serializer):
    resposta = serializers.CharField()
    id_jogador = serializers.IntegerField()
    id_rodada = serializers.IntegerField()