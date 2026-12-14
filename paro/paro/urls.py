from django.contrib import admin
from django.urls import path, include
from rest_framework import routers 
from jogo.views.sala_views import SalaViewSet
from jogo.views.jogador_views import JogadorViewSet
from jogo.views.categorias_views import CategoriasViewSet
from jogo.views.rodada_views import RodadaViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView 
from drf_yasg.views import get_schema_view 
from drf_yasg import openapi 
from rest_framework import permissions 
from django.conf import settings
from django.conf.urls.static import static

router = routers.DefaultRouter() 
router.register(r'salas', SalaViewSet) 
router.register(r'jogadores', JogadorViewSet)
router.register(r'categorias', CategoriasViewSet)
router.register(r'rodadas', RodadaViewSet)

schema_view = get_schema_view( 
    openapi.Info( 
        title="API Parô", 
        default_version='v1', 
        description="Documentação da API do jogo Parô",  
        license=openapi.License(name="MIT"), 
    ), 
    public=True, 
    permission_classes=(permissions.AllowAny,), 
) 

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(router.urls)),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('schema/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)