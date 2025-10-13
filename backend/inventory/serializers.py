from rest_framework import serializers
from .models import TipoEvento, Bodega, Cliente, Manteleria, Cubierto, Loza, Cristaleria, Silla, Mesa, SalaLounge, Periquera, Carpa, PistaTarima, Extra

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