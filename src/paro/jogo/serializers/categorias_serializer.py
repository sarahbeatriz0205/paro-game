from rest_framework import serializers
from ..models.categoria import Categoria

class CategoriasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nome']