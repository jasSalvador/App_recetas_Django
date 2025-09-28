from django.urls import path 
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('contacto', views.contacto, name='contacto'),
    path('receta/<int:receta_id>/', views.detalle_receta, name='detalle_receta'),
    path('confirmacion', views.mensaje_confirmacion, name='confirmacion')
]

