from rest_framework import viewsets
from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import AllowAny
from ..models.categoria import Categoria
from ..serializers.categorias_serializer import CategoriasSerializer
from ..services.categorias_services import CategoriasServices

class CategoriasViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriasSerializer

    def get_permissions(self):
        return [AllowAny()]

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
    
    @swagger_auto_schema(auto_schema=None)
    def list(self, request, *args, **kwargs):
        raise MethodNotAllowed('GET')

    @swagger_auto_schema(method='GET', responses={200: CategoriasSerializer})
    @action(detail=False, methods=['get'])
    def listar(self, request):
        categorias = CategoriasServices.listar_categorias()
        return Response(CategoriasSerializer(categorias, many=True).data, 200)

    @swagger_auto_schema(request_body=CategoriasSerializer, method='POST', responses={201: CategoriasSerializer})
    @action(detail=False, methods=['post'])
    def criar_categoria(self, request):
        serializer = CategoriasSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        categoria_add = CategoriasServices.adicionar_categoria(**serializer.validated_data)
        return Response(CategoriasSerializer(categoria_add).data, 201)