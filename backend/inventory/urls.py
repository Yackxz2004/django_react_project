from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TipoEventoViewSet, BodegaViewSet, ClienteViewSet, ManteleriaViewSet, CubiertoViewSet

router = DefaultRouter()
router.register(r'tipos-evento', TipoEventoViewSet, basename='tipo evento')
router.register(r'bodegas', BodegaViewSet, basename='bodega')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'mantelerias', ManteleriaViewSet, basename='manteleria')
router.register(r'cubiertos', CubiertoViewSet, basename='cubierto')

urlpatterns = [
    path('', include(router.urls)),
]
