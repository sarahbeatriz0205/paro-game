from rest_framework import serializers
from ..models.sala import Sala
from .jogadores_serializer import JogadoresSerializer
from .categorias_serializer import CategoriasSerializer

class SalaSerializer(serializers.ModelSerializer):
    jogadores = JogadoresSerializer(many=True, read_only=True)
    categorias = CategoriasSerializer(many=True, read_only=True)
    
    class Meta:
        model = Sala
        fields = ['id', 'codigo', 'qtd_rodadas', 'jogadores', 'categorias', 'ativada', 'status']

class CriarSalaSerializer(serializers.Serializer):
    qtd_rodadas = serializers.IntegerField(default=5)
    tempo = serializers.IntegerField()
    categorias = serializers.ListField(child=serializers.CharField())
    nome_organizador = serializers.CharField()

class EntrarNaSalaSerializer(serializers.Serializer):
    codigo = serializers.IntegerField()
    jogador_id = serializers.IntegerField()