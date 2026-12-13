from rest_framework import serializers
from ..models.jogador import Jogador

class JogadoresSerializer(serializers.Serializer):
    nome = serializers.CharField()

class JogadorOrganizadorSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    foto = serializers.ImageField(required=False, allow_null=True)

class JogadorRespostaSerializer(serializers.Serializer):
    nome = serializers.CharField()
