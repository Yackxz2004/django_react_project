from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TipoEventoViewSet, BodegaViewSet, ClienteViewSet, ManteleriaViewSet, CubiertoViewSet, LozaViewSet, 
    CristaleriaViewSet, SillaViewSet, MesaViewSet, SalaLoungeViewSet, PeriqueraViewSet, CarpaViewSet, 
    PistaTarimaViewSet, ExtraViewSet, EventoViewSet, ContentTypeViewSet
)

router = DefaultRouter()
router.register(r'tipos-evento', TipoEventoViewSet, basename='tipo evento')
router.register(r'bodegas', BodegaViewSet, basename='bodega')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'mantelerias', ManteleriaViewSet, basename='manteleria')
router.register(r'cubiertos', CubiertoViewSet, basename='cubierto')
router.register(r'lozas', LozaViewSet, basename='loza')
router.register(r'cristalerias', CristaleriaViewSet, basename='cristaleria')
router.register(r'sillas', SillaViewSet, basename='silla')
router.register(r'mesas', MesaViewSet, basename='mesa')
router.register(r'salas-lounge', SalaLoungeViewSet, basename='sala-lounge')
router.register(r'periqueras', PeriqueraViewSet, basename='periquera')
router.register(r'carpas', CarpaViewSet, basename='carpa')
router.register(r'pistas-tarimas', PistaTarimaViewSet, basename='pista-tarima')
router.register(r'extras', ExtraViewSet, basename='extra')
router.register(r'eventos', EventoViewSet, basename='evento')
router.register(r'content-types', ContentTypeViewSet, basename='content-type')

urlpatterns = [
    path('', include(router.urls)),
]
