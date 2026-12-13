from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.decorators import action
from drf_yasg.utils import swagger_auto_schema
from ..serializers.sala_serializer import SalaSerializer, CriarSalaSerializer, EntrarNaSalaSerializer
from ..services.sala_services import SalaServices
from ..models.sala import Sala

class SalaViewSet(viewsets.ModelViewSet):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer

    @swagger_auto_schema(auto_schema=None)
    def create(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
    
    @swagger_auto_schema(auto_schema=None)
    def destroy(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
    
    @swagger_auto_schema(auto_schema=None)
    def update(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')

    def get_permissions(self):
        if self.action == 'criar_sala':
            return [IsAuthenticated()]
        return [AllowAny()]     

    # pega salas ativadas
    def get_queryset(self):
        return SalaServices.listar_salas_ativadas()

    @swagger_auto_schema(request_body=EntrarNaSalaSerializer, method='post', responses={200: SalaSerializer})
    @action(detail=False, methods=['post'], serializer_class=EntrarNaSalaSerializer)
    def entrar_na_sala(self, request):
        try:
            serializer = EntrarNaSalaSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            sala = SalaServices.entrar_na_sala(**serializer.validated_data)
            return Response(SalaSerializer(sala).data, 200) # redirect vai ser tratado no frontend
        except:
            return Response({'detail': 'Ops! Ocorreu um erro!'}, status=400)

   
    @swagger_auto_schema(request_body=CriarSalaSerializer, method='post', responses={201: SalaSerializer})
    @action(detail=False, methods=['post'], serializer_class=CriarSalaSerializer)
    def criar_sala(self, request):
        try:
            serializer = CriarSalaSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            sala = SalaServices.criar_sala(**serializer.validated_data)
            return Response(SalaSerializer(sala).data, 201)
        except Exception as e:
            return Response({'detail': str(e)}, 400)