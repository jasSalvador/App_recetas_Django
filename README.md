# 🧁 App de Recetas - Proyecto Django

Sitio web para explorar recetas de cocina. 

## Secciones del sitio 📌
- Página de inicio con lista de recetas
- Página de detalle para cada receta 
- Página de contacto con formulario
- Página para confirmación de mensaje enviado
- Página 404 
- Navbar y footer en todas las páginas
- Diseño responsivo con Bootstrap

## Funcionalidades ✨
- Las recetas se guardan en la base de datos (sqlite)
- Las páginas se generan dinamicamente con vistas y templates
- El sitio usa herencia de templates (base.html)
- Formulario con validación y mensaje de advertencia si está incompleto
- Manejo de errores: con página 404 si la receta no existe
- Las URLs se manejan con `{% url %}`
- Las imágenes estan en la carpeta static/
- Estilos personalizados con CSS
- Proyecto en modo desarrollo 

## Ejecución 🚀
1. Clona o descarga el repositorio
2. Activa el entorno virtual
    `.\venv\Scripts\activate`
3. Ejecuta las migraciones
    `python manage.py migrate`
4. Inicia el servidor
    `python manage.py runserver`
5. Abre el navegador
    `http://127.0.0.1:8000`

## Datos en Base de Datos 📂
Las recetas fueron ingresadas manualmente desde el panel de administración de Django.
Para acceder y agregar, editar o eliminar recetas facilmente:
1. Crea un superusuario:
    `python manage.py createsuperuser`
2. Inicia el servidor
    `python manage.py runserver`
3. Inicia sesión con el superusuario:
    `http://127.0.0.1:8000/admin`


## Autora 👩‍💻

Jasmin 
Fan del código bonito ✨
