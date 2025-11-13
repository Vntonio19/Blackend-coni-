from django.db import models

class Vehiculo(models.Model):
    TIPO_VEHICULO_CHOICES = [
        ('CAMION', 'Camión'),
        ('FURGON', 'Furgón'),
        ('BUS', 'Bus'),
    ]

    patente = models.CharField(max_length=10, unique=True)
    tipo = models.CharField(max_length=10, choices=TIPO_VEHICULO_CHOICES)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.PositiveIntegerField()
    capacidad_kg = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.patente} - {self.tipo}'


class Aeronave(models.Model):
    TIPO_AERONAVE_CHOICES = [
        ('AVION', 'Avión'),
        ('HELICOPTERO', 'Helicóptero'),
    ]

    matricula = models.CharField(max_length=15, unique=True)
    tipo = models.CharField(max_length=15, choices=TIPO_AERONAVE_CHOICES)
    modelo = models.CharField(max_length=50)
    fabricante = models.CharField(max_length=50)
    capacidad_kg = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.matricula} - {self.tipo}'


class Conductor(models.Model):
    RUT = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=20)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f'{self.nombre} ({self.RUT})'


class Piloto(models.Model):
    RUT = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    certificacion = models.CharField(max_length=50)
    horas_vuelo = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.nombre} ({self.RUT})'


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    rut = models.CharField(max_length=12, unique=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)

    def __str__(self):
        return f'{self.nombre} - {self.rut}'


class Ruta(models.Model):
    TIPO_TRANSPORTE_CHOICES = [
        ('TERRESTRE', 'Terrestre'),
        ('AEREO', 'Aéreo'),
    ]

    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    tipo_transporte = models.CharField(max_length=10, choices=TIPO_TRANSPORTE_CHOICES)
    distancia_km = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.origen} -> {self.destino} ({self.tipo_transporte})'


class Despacho(models.Model):
    ESTADO_DESPACHO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_RUTA', 'En ruta'),
        ('ENTREGADO', 'Entregado'),
    ]

    codigo = models.CharField(max_length=20, unique=True)
    fecha = models.DateField()
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE, related_name='despachos')
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True)
    aeronave = models.ForeignKey(Aeronave, on_delete=models.SET_NULL, null=True, blank=True)
    conductor = models.ForeignKey(Conductor, on_delete=models.SET_NULL, null=True, blank=True)
    piloto = models.ForeignKey(Piloto, on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=10, choices=ESTADO_DESPACHO_CHOICES, default='PENDIENTE')

    def __str__(self):
        return f'Despacho {self.codigo} - {self.estado}'


class Carga(models.Model):
    TIPO_CARGA_CHOICES = [
        ('GENERAL', 'Carga general'),
        ('REFRIGERADA', 'Refrigerada'),
        ('PELIGROSA', 'Peligrosa'),
    ]

    despacho = models.ForeignKey(Despacho, on_delete=models.CASCADE, related_name='cargas')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cargas')
    descripcion = models.CharField(max_length=200)
    peso_kg = models.PositiveIntegerField()
    tipo = models.CharField(max_length=15, choices=TIPO_CARGA_CHOICES)
    valor_asegurado = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f'{self.descripcion} ({self.peso_kg} kg)'
