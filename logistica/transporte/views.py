from rest_framework import viewsets, permissions, filters
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .models import (
    Vehiculo, Aeronave, Conductor, Piloto,
    Ruta, Despacho, Cliente, Carga
)
from .serializers import (
    VehiculoSerializer, AeronaveSerializer, ConductorSerializer, PilotoSerializer,
    RutaSerializer, DespachoSerializer, ClienteSerializer, CargaSerializer
)


class IsAuthenticatedOrReadOnly(permissions.IsAuthenticatedOrReadOnly):
    """
    Lectura abierta, pero escritura solo autenticado.
    """
    pass


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['patente', 'tipo', 'marca']
    ordering_fields = ['patente', 'capacidad_kg']


class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['matricula', 'tipo', 'modelo']


class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [permissions.IsAuthenticated]  # solo personal autorizado
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre', 'RUT']


class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [permissions.IsAuthenticated]  # solo personal autorizado
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre', 'RUT']


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre', 'rut']


class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['origen', 'destino', 'tipo_transporte']


class DespachoViewSet(viewsets.ModelViewSet):
    """
    Registro de despachos: debe requerir JWT.
    """
    queryset = Despacho.objects.select_related('ruta').all()
    serializer_class = DespachoSerializer
    permission_classes = [permissions.IsAuthenticated]  # solo usuarios autenticados
    filter_backends = [filters.SearchFilter]
    search_fields = ['codigo', 'estado', 'ruta__origen', 'ruta__destino']


class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.select_related('cliente', 'despacho').all()
    serializer_class = CargaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['descripcion', 'tipo', 'cliente__nombre']
