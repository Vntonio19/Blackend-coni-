from django.urls import path
from django.shortcuts import render
from .models import Despacho, Ruta, Vehiculo, Aeronave

def dashboard(request):
    despachos = Despacho.objects.all().order_by('-fecha')[:10]
    rutas = Ruta.objects.all()[:5]
    vehiculos = Vehiculo.objects.all()[:5]
    aeronaves = Aeronave.objects.all()[:5]
    context = {
        'despachos': despachos,
        'rutas': rutas,
        'vehiculos': vehiculos,
        'aeronaves': aeronaves,
    }
    return render(request, 'transporte/dashboard.html', context)

urlpatterns = [
    path('', dashboard, name='dashboard'),
]
