from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import TipoEvento, Bodega, Cliente, Manteleria, Cubierto
from .serializers import TipoEventoSerializer, BodegaSerializer, ClienteSerializer, ManteleriaSerializer, CubiertoSerializer

class TipoEventoViewSet(viewsets.ModelViewSet):
    queryset = TipoEvento.objects.all()
    serializer_class = TipoEventoSerializer
    permission_classes = [IsAuthenticated]

class BodegaViewSet(viewsets.ModelViewSet):
    queryset = Bodega.objects.all()
    serializer_class = BodegaSerializer
    permission_classes = [IsAuthenticated]

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]

class ManteleriaViewSet(viewsets.ModelViewSet):
    queryset = Manteleria.objects.all().order_by('-created_at')
    serializer_class = ManteleriaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class CubiertoViewSet(viewsets.ModelViewSet):
    queryset = Cubierto.objects.all().order_by('-created_at')
    serializer_class = CubiertoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']