import os
import django
from datetime import date

# Configura el entorno de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend_Libreria.settings")
django.setup()

from django.contrib.auth.models import User
from app_Libreria.models import Blog, Evento

def poblar_blog_y_eventos():
    """Puebla la base de datos con un blog y un evento."""
    print("Poblando con blog y evento...")

    # Obtener un usuario para asociarlo al blog
    user = User.objects.filter(is_superuser=True).first()
    if not user:
        user = User.objects.create_superuser(username='admin', password='password', email='admin@example.com')

    # Crear un blog
    Blog.objects.get_or_create(
        titulo="El auge de la literatura latinoamericana",
        defaults={
            'contenido': 'Contenido del blog sobre el boom latinoamericano.',
            'autor': user,
            'fechapublicacion': date.today(),
            'imagen': 'eventos/Realismo_magico.PNG'
        }
    )

    # Crear un evento
    Evento.objects.get_or_create(
        titulo="Firma de libros con Isabel Allende",
        defaults={
            'descripcion': 'La aclamada autora Isabel Allende estará firmando ejemplares de su nuevo libro.',
            'fecha': date.today(),
            'ubicacion': 'Librería Central',
            'imagen': 'eventos/jardin.PNG'
        }
    )

    print("Blog y evento añadidos.")

if __name__ == "__main__":
    poblar_blog_y_eventos()
    print("Proceso de población de blog y eventos finalizado.")
