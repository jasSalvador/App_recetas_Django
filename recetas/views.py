from django.shortcuts import render, redirect, get_object_or_404
from .models import Receta
from django.contrib import messages


#funcion para inicio
def inicio(request):
    # recetas = Receta.objects.all()
    recetas = Receta.objects.order_by('-id') #las ordena
    return render(request, 'inicio.html', {'recetas': recetas})


#para vista mostrar la receta completa / error 404 si receta no existe
def detalle_receta(request, receta_id):
    # receta = Receta.objects.get(pk=receta_id)
    receta = get_object_or_404(Receta, pk=receta_id)
    return render(request, 'detalle.html', {'receta': receta})


#vista mensaje confirmacion form
def mensaje_confirmacion(request):
    return render(request, 'confirmacion.html')


#manejo form y redireccion al mensaje de confirmacion
def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        mensaje = request.POST.get('mensaje')
        #validando q se ingresen todos los datos
        if not nombre or not email or not mensaje:
            messages.warning(request, 'Debes ingresar todos los datos')
            return render(request, 'contacto.html')

        return redirect('confirmacion')
    return render(request, 'contacto.html')