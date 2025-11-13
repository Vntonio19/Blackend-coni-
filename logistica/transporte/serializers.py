from rest_framework import serializers
from .models import (
    Vehiculo, Aeronave, Conductor, Piloto,
    Ruta, Despacho, Cliente, Carga
)

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = '__all__'


class AeronaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aeronave
        fields = '__all__'


class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = '__all__'


class PilotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Piloto
        fields = '__all__'


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class RutaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ruta
        fields = '__all__'


class CargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carga
        fields = '__all__'


class DespachoSerializer(serializers.ModelSerializer):
    ruta = RutaSerializer(read_only=True)
    ruta_id = serializers.PrimaryKeyRelatedField(
        queryset=Ruta.objects.all(), source='ruta', write_only=True
    )

    class Meta:
        model = Despacho
        fields = [
            'id', 'codigo', 'fecha', 'estado',
            'ruta', 'ruta_id', 'vehiculo', 'aeronave', 'conductor', 'piloto'
        ]
