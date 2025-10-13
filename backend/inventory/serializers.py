from rest_framework import serializers
from .models import (
    TipoEvento, Bodega, Cliente, Manteleria, Cubierto, Loza, Cristaleria, Silla, Mesa, SalaLounge, 
    Periquera, Carpa, PistaTarima, Extra, Evento, EventoMobiliario
)
from django.contrib.contenttypes.models import ContentType

class TipoEventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoEvento
        fields = ['id', 'nombre', 'descripcion']

class BodegaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bodega
        fields = ['id', 'nombre', 'ubicacion', 'descripcion']

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'nombre', 'apellido', 'tipo_evento', 'cantidad_aprox', 'numero', 'comentarios']

class ManteleriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manteleria
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class CubiertoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cubierto
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class LozaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loza
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class CristaleriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cristaleria
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class SillaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Silla
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class MesaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mesa
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class SalaLoungeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaLounge
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class PeriqueraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Periquera
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class CarpaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carpa
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class PistaTarimaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PistaTarima
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class ExtraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Extra
        fields = ['id', 'producto', 'descripcion', 'cantidad', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class EventoMobiliarioSerializer(serializers.ModelSerializer):
    # Campo para obtener el nombre del producto del mobiliario (solo lectura)
    producto_nombre = serializers.CharField(source='content_object.producto', read_only=True)
    # Campo para identificar el tipo de modelo de mobiliario (ej. 'silla', 'mesa')
    content_type_name = serializers.CharField(source='content_type.model', read_only=True)

    class Meta:
        model = EventoMobiliario
        fields = ['id', 'cantidad', 'content_type', 'object_id', 'producto_nombre', 'content_type_name']


class MobiliarioField(serializers.Field):
    def to_representation(self, value):
        # Esto no se usará para serializar, solo para deserializar
        return []

    def to_internal_value(self, data):
        # `data` es la lista de ítems de mobiliario del frontend
        return data


class EventoSerializer(serializers.ModelSerializer):
    # Serializer anidado para mostrar el mobiliario asignado (solo lectura)
    mobiliario_asignado = EventoMobiliarioSerializer(many=True, read_only=True)
    # Campo para recibir la lista de mobiliario en la creación/actualización (solo escritura)
    mobiliario = MobiliarioField(write_only=True, required=False)
    # Campo para mostrar el nombre del tipo de evento (solo lectura)
    tipo_evento_nombre = serializers.CharField(source='tipo_evento.nombre', read_only=True)

    class Meta:
        model = Evento
        fields = [
            'id', 'nombre', 'tipo_evento', 'tipo_evento_nombre', 'cantidad_personas', 'responsable', 
            'lugar', 'estado', 'fecha_inicio', 'hora_inicio', 'mobiliario_asignado', 'mobiliario',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']