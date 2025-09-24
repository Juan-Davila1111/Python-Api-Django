from django.db import models

# Create your models here.
class Users(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.TextField(blank=True)
    direccion = models.TextField(blank=True)
    telefono = models.IntegerField(default=3000000000)

    def __str__(self):
        return self.nombre