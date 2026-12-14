from rest_framework import serializers
from ..models.rodada import Rodada

class RodadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rodada
        fields = '__all__'