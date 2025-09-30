from rest_framework import serializers
from .models import TipoEvento, Bodega, Cliente, Manteleria, Cubierto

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