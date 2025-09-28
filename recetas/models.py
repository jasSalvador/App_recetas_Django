from django.db import models

# Create your models here.
#modelo receta
class Receta(models.Model):
    nombre = models.CharField(max_length=100)
    ingredientes = models.TextField()
    instrucciones = models.TextField()
    imagen = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre