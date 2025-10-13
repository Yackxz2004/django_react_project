from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import TipoEvento, Bodega, Cliente, Manteleria, Cubierto, Loza, Cristaleria, Silla, Mesa, SalaLounge, Periquera, Carpa, PistaTarima, Extra
from .serializers import TipoEventoSerializer, BodegaSerializer, ClienteSerializer, ManteleriaSerializer, CubiertoSerializer, LozaSerializer, CristaleriaSerializer, SillaSerializer, MesaSerializer, SalaLoungeSerializer, PeriqueraSerializer, CarpaSerializer, PistaTarimaSerializer, ExtraSerializer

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

class LozaViewSet(viewsets.ModelViewSet):
    queryset = Loza.objects.all().order_by('-created_at')
    serializer_class = LozaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class CristaleriaViewSet(viewsets.ModelViewSet):
    queryset = Cristaleria.objects.all().order_by('-created_at')
    serializer_class = CristaleriaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class SillaViewSet(viewsets.ModelViewSet):
    queryset = Silla.objects.all().order_by('-created_at')
    serializer_class = SillaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class MesaViewSet(viewsets.ModelViewSet):
    queryset = Mesa.objects.all().order_by('-created_at')
    serializer_class = MesaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class SalaLoungeViewSet(viewsets.ModelViewSet):
    queryset = SalaLounge.objects.all().order_by('-created_at')
    serializer_class = SalaLoungeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class PeriqueraViewSet(viewsets.ModelViewSet):
    queryset = Periquera.objects.all().order_by('-created_at')
    serializer_class = PeriqueraSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class CarpaViewSet(viewsets.ModelViewSet):
    queryset = Carpa.objects.all().order_by('-created_at')
    serializer_class = CarpaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class PistaTarimaViewSet(viewsets.ModelViewSet):
    queryset = PistaTarima.objects.all().order_by('-created_at')
    serializer_class = PistaTarimaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']

class ExtraViewSet(viewsets.ModelViewSet):
    queryset = Extra.objects.all().order_by('-created_at')
    serializer_class = ExtraSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['producto', 'descripcion']