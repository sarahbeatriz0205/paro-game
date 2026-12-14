from rest_framework import viewsets
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticated, AllowAny
from ..models.jogador import Jogador
from ..services.jogador_services import JogadorServices
from ..serializers.jogadores_serializer import JogadoresSerializer, JogadorOrganizadorSerializer, JogadorRespostaSerializer

class JogadorViewSet(viewsets.ModelViewSet):
    queryset = Jogador.objects.all()
    serializer_class = JogadoresSerializer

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

    def get_permissions(self):
        if self.action in ['criar_jogador', 'criar_jogador_organizador']:
            return [AllowAny()]
        return [IsAuthenticated()]   

    @swagger_auto_schema(request_body=JogadoresSerializer, method='POST', responses={201: JogadorRespostaSerializer})
    @action(detail=False, methods=['post'])
    def criar_jogador(self, request):
            serializer = JogadoresSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
                        
            JogadorServices.criar_jogador(**serializer.validated_data)
            return Response("Jogador criado com sucesso!", 201)
        
    @swagger_auto_schema(request_body=JogadorOrganizadorSerializer, method='POST', responses={201: JogadorRespostaSerializer})
    @action(detail=False, methods=['post'])
    def criar_jogador_organizador(self, request):
        try:
            serializer = JogadorOrganizadorSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            JogadorServices.criar_jogador_organizador(**serializer.validated_data)
            return Response("Organizador criado com sucesso!", 201)
        except Exception as e:
            raise Exception(e)