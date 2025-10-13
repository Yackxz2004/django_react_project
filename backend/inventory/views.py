from rest_framework import serializers, viewsets, filters, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db import transaction
from django.contrib.contenttypes.models import ContentType
from rest_framework.permissions import IsAuthenticated
from .models import (
    TipoEvento, Bodega, Cliente, Manteleria, Cubierto, Loza, Cristaleria, Silla, Mesa, SalaLounge, 
    Periquera, Carpa, PistaTarima, Extra, Evento, EventoMobiliario
)
from .serializers import (
    TipoEventoSerializer, BodegaSerializer, ClienteSerializer, ManteleriaSerializer, CubiertoSerializer, 
    LozaSerializer, CristaleriaSerializer, SillaSerializer, MesaSerializer, SalaLoungeSerializer, 
    PeriqueraSerializer, CarpaSerializer, PistaTarimaSerializer, ExtraSerializer, EventoSerializer
)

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


# --- Vistas para Eventos con lógica de negocio ---

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all().order_by('-created_at')
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return super().get_queryset().prefetch_related('mobiliario_asignado__content_object')

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        mobiliario_data = serializer.validated_data.pop('mobiliario', [])

        # 1. Validar stock
        for item in mobiliario_data:
            content_type = ContentType.objects.get_for_id(item['content_type_id'])
            model_class = content_type.model_class()
            try:
                obj = model_class.objects.get(id=item['object_id'])
                if obj.cantidad < item['cantidad']:
                    return Response(
                        {'error': f"No hay suficiente stock para {obj.producto}. Disponible: {obj.cantidad}"},
                        status=status.HTTP_400_BAD_REQUEST
                    )
            except model_class.DoesNotExist:
                return Response(
                    {'error': f"El item de mobiliario con id {item['object_id']} no existe."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # 2. Crear evento y reducir stock
        evento = serializer.save()
        for item in mobiliario_data:
            content_type = ContentType.objects.get_for_id(item['content_type_id'])
            model_class = content_type.model_class()
            obj = model_class.objects.get(id=item['object_id'])
            obj.cantidad -= item['cantidad']
            obj.save()

            EventoMobiliario.objects.create(
                evento=evento,
                content_type=content_type,
                object_id=obj.id,
                cantidad=item['cantidad']
            )

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)

        mobiliario_data = serializer.validated_data.pop('mobiliario', None)
        new_estado = serializer.validated_data.get('estado')

        # Devolver inventario si el evento se finaliza o cancela
        if new_estado in ['Finalizado', 'Cancelado'] and instance.estado not in ['Finalizado', 'Cancelado']:
            for item_asignado in instance.mobiliario_asignado.all():
                item_asignado.content_object.cantidad += item_asignado.cantidad
                item_asignado.content_object.save()
            instance.mobiliario_asignado.all().delete()

        # Si se está actualizando el mobiliario
        if mobiliario_data is not None:
            # 1. Devolver inventario antiguo
            for item_asignado in instance.mobiliario_asignado.all():
                item_asignado.content_object.cantidad += item_asignado.cantidad
                item_asignado.content_object.save()
            instance.mobiliario_asignado.all().delete()

            # 2. Validar y asignar nuevo inventario
            for item in mobiliario_data:
                content_type = ContentType.objects.get_for_id(item['content_type_id'])
                model_class = content_type.model_class()
                obj = model_class.objects.get(id=item['object_id'])
                if obj.cantidad < item['cantidad']:
                    raise serializers.ValidationError(f"No hay suficiente stock para {obj.producto}. Disponible: {obj.cantidad}")
                
                obj.cantidad -= item['cantidad']
                obj.save()
                EventoMobiliario.objects.create(
                    evento=instance,
                    content_type=content_type,
                    object_id=obj.id,
                    cantidad=item['cantidad']
                )

        self.perform_update(serializer)
        return Response(serializer.data)


# Vista para obtener los tipos de contenido de mobiliario
class ContentTypeViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = ContentType.objects.filter(
        app_label='inventory',
        model__in=['manteleria', 'cubierto', 'loza', 'cristaleria', 'silla', 'mesa', 'salalounge', 'periquera', 'carpa', 'pistatarima', 'extra']
    ).order_by('model')
    serializer_class = serializers.Serializer # Un serializer genérico es suficiente

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        # Devolver tanto el nombre del modelo (para la lógica) como el verbose_name (para mostrar)
        data = [{'id': ct.id, 'model': ct.model, 'name': ct.model_class()._meta.verbose_name} for ct in queryset]
        return Response(data)