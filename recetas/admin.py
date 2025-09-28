from django.contrib import admin

# Register your models here.
#importamos el modelo Receta
from .models import Receta

admin.site.register(Receta)