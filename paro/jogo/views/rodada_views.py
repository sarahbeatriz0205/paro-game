from rest_framework import viewsets
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated, AllowAny
from ..models.rodada import Rodada
from ..services.rodada_services import RodadaServices
from ..serializers.resposta_serializer import RespostaSerializer
from ..serializers.rodada_serializer import RodadaSerializer

class RodadaViewSet(viewsets.ModelViewSet):
    queryset = Rodada.objects.all()
    serializer_class = RodadaSerializer
    @swagger_auto_schema(auto_schema=None)
    def create(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
            
    @swagger_auto_schema(auto_schema=None)
    def destroy(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
            
    @swagger_auto_schema(auto_schema=None)
    def update(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
        
    @swagger_auto_schema(auto_schema=None)
    def partial_update(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')

    @swagger_auto_schema(request_body=RespostaSerializer, method='POST', responses={200: RespostaSerializer})
    @action(detail=False, methods=['post'])
    def enviar_resposta(self, request):
        serializer = RespostaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        resposta = RodadaServices.enviar_resposta(**serializer.validated_data)
        return Response(RespostaSerializer(resposta).data, 200)