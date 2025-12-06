
import os
import django
from datetime import date

# Configura el entorno de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend_Libreria.settings")
django.setup()

from app_Libreria.models import Autor, Editorial, Libro

def limpiar_datos():
    """Elimina todos los datos de las tablas Autor, Editorial y Libro."""
    print("Eliminando datos antiguos...")
    Libro.objects.all().delete()
    Autor.objects.all().delete()
    Editorial.objects.all().delete()
    print("Datos eliminados.")

def poblar_datos():
    """Puebla la base de datos con 70 libros, 7 por cada una de las 10 categorías."""
    print("Poblando con nuevos datos...")

    # Editoriales
    editoriales_data = [
        {"nombre": "Anagrama", "pais": "España"},
        {"nombre": "Penguin Random House", "pais": "Internacional"},
        {"nombre": "Planeta", "pais": "España"},
        {"nombre": "Seix Barral", "pais": "España"},
        {"nombre": "Alfaguara", "pais": "Internacional"},
        {"nombre": "Alianza Editorial", "pais": "España"},
        {"nombre": "Cátedra", "pais": "España"},
    ]
    
    editorial_objs = {}
    for data in editoriales_data:
        editorial, _ = Editorial.objects.get_or_create(nombre=data['nombre'], defaults=data)
        editorial_objs[data['nombre']] = editorial

    # Autores
    autores_data = [
        {"nombre": "Gabriel", "apellido": "García Márquez", "nacionalidad": "Colombiano"},
        {"nombre": "Haruki", "apellido": "Murakami", "nacionalidad": "Japonés"},
        {"nombre": "Isabel", "apellido": "Allende", "nacionalidad": "Chilena"},
        {"nombre": "Julio", "apellido": "Cortázar", "nacionalidad": "Argentino"},
        {"nombre": "Mario", "apellido": "Vargas Llosa", "nacionalidad": "Peruano"},
        {"nombre": "Jorge Luis", "apellido": "Borges", "nacionalidad": "Argentino"},
        {"nombre": "Virginia", "apellido": "Woolf", "nacionalidad": "Británica"},
    ]

    autor_objs = {}
    for data in autores_data:
        autor, _ = Autor.objects.get_or_create(nombre=data['nombre'], apellido=data['apellido'], defaults={'nacionalidad': data.get('nacionalidad', 'Desconocida'), 'fechanacimiento': '1900-01-01'})
        autor_objs[f'{data["nombre"]} {data["apellido"]}'] = autor

    # Libros (7 por categoría, 10 categorías)
    libros_data = [
        # Ficción (FIC) - 7
        {"titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "editorial": "Penguin Random House", "genero": "FIC"},
        {"titulo": "Crónica de una muerte anunciada", "autor": "Gabriel García Márquez", "editorial": "Planeta", "genero": "FIC"},
        {"titulo": "Rayuela", "autor": "Julio Cortázar", "editorial": "Alfaguara", "genero": "FIC"},
        {"titulo": "La ciudad y los perros", "autor": "Mario Vargas Llosa", "editorial": "Seix Barral", "genero": "FIC"},
        {"titulo": "Ficciones", "autor": "Jorge Luis Borges", "editorial": "Alianza Editorial", "genero": "FIC"},
        {"titulo": "El Aleph", "autor": "Jorge Luis Borges", "editorial": "Alianza Editorial", "genero": "FIC"},
        {"titulo": "Mrs Dalloway", "autor": "Virginia Woolf", "editorial": "Alianza Editorial", "genero": "FIC"},

        # Romance (ROM) - 7
        {"titulo": "El amor en los tiempos del cólera", "autor": "Gabriel García Márquez", "editorial": "Alfaguara", "genero": "ROM"},
        {"titulo": "Tokio Blues (Norwegian Wood)", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "ROM"},
        {"titulo": "De amor y de sombra", "autor": "Isabel Allende", "editorial": "Planeta", "genero": "ROM"},
        {"titulo": "La tía Julia y el escribidor", "autor": "Mario Vargas Llosa", "editorial": "Alfaguara", "genero": "ROM"},
        {"titulo": "Del amor y otros demonios", "autor": "Gabriel García Márquez", "editorial": "Penguin Random House", "genero": "ROM"},
        {"titulo": "Sputnik, mi amor", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "ROM"},
        {"titulo": "Travesuras de la niña mala", "autor": "Mario Vargas Llosa", "editorial": "Alfaguara", "genero": "ROM"},

        # Fantasía (FAN) - 7
        {"titulo": "1Q84", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "FAN"},
        {"titulo": "Kafka en la orilla", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "FAN"},
        {"titulo": "Orlando", "autor": "Virginia Woolf", "editorial": "Alianza Editorial", "genero": "FAN"},
        {"titulo": "La caza del carnero salvaje", "autor": "Haruki Murakami", "editorial": "Anagrama", "genero": "FAN"},
        {"titulo": "Baila, baila, baila", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "FAN"},
        {"titulo": "Crónica del pájaro que da cuerda al mundo", "autor": "Haruki Murakami", "editorial": "Cátedra", "genero": "FAN"},
        {"titulo": "El Señor de los Anillos", "autor": "J.R.R. Tolkien", "editorial": "Planeta", "genero": "FAN"},

        # Historia (HIS) - 7
        {"titulo": "La fiesta del Chivo", "autor": "Mario Vargas Llosa", "editorial": "Alfaguara", "genero": "HIS"},
        {"titulo": "El general en su laberinto", "autor": "Gabriel García Márquez", "editorial": "Alfaguara", "genero": "HIS"},
        {"titulo": "Homenaje a Cataluña", "autor": "George Orwell", "editorial": "Anagrama", "genero": "HIS"},
        {"titulo": "Conversación en La Catedral", "autor": "Mario Vargas Llosa", "editorial": "Alfaguara", "genero": "HIS"},
        {"titulo": "Inés del alma mía", "autor": "Isabel Allende", "editorial": "Planeta", "genero": "HIS"},
        {"titulo": "La guerra del fin del mundo", "autor": "Mario Vargas Llosa", "editorial": "Alfaguara", "genero": "HIS"},
        {"titulo": "Largo pétalo de mar", "autor": "Isabel Allende", "editorial": "Planeta", "genero": "HIS"},

        # Ciencia Ficción (CIE) - 7
        {"titulo": "1984", "autor": "George Orwell", "editorial": "Anagrama", "genero": "CIE"},
        {"titulo": "Un mundo feliz", "autor": "Aldous Huxley", "editorial": "Penguin Random House", "genero": "CIE"},
        {"titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "editorial": "Anagrama", "genero": "CIE"},
        {"titulo": "Dune", "autor": "Frank Herbert", "editorial": "Anagrama", "genero": "CIE"},
        {"titulo": "Crónicas marcianas", "autor": "Ray Bradbury", "editorial": "Planeta", "genero": "CIE"},
        {"titulo": "El juego de Ender", "autor": "Orson Scott Card", "editorial": "Seix Barral", "genero": "CIE"},
        {"titulo": "Neuromante", "autor": "William Gibson", "editorial": "Planeta", "genero": "CIE"},

        # Biografía (BIO) - 7
        {"titulo": "Paula", "autor": "Isabel Allende", "editorial": "Planeta", "genero": "BIO"},
        {"titulo": "Una habitación propia", "autor": "Virginia Woolf", "editorial": "Seix Barral", "genero": "BIO"},
        {"titulo": "Sin blanca en París y Londres", "autor": "George Orwell", "editorial": "Anagrama", "genero": "BIO"},
        {"titulo": "Vivir para contarla", "autor": "Gabriel García Márquez", "editorial": "Alfaguara", "genero": "BIO"},
        {"titulo": "El camino a Wigan Pier", "autor": "George Orwell", "editorial": "Anagrama", "genero": "BIO"},
        {"titulo": "Tres guineas", "autor": "Virginia Woolf", "editorial": "Seix Barral", "genero": "BIO"},
        {"titulo": "Steve Jobs", "autor": "Walter Isaacson", "editorial": "Penguin Random House", "genero": "BIO"},

        # Misterio (MIST) - 7
        {"titulo": "El misterio del tren azul", "autor": "Agatha Christie", "editorial": "Planeta", "genero": "MIST"},
        {"titulo": "Muerte en el Nilo", "autor": "Agatha Christie", "editorial": "Planeta", "genero": "MIST"},
        {"titulo": "El código Da Vinci", "autor": "Dan Brown", "editorial": "Planeta", "genero": "MIST"},
        {"titulo": "La sombra del viento", "autor": "Carlos Ruiz Zafón", "editorial": "Planeta", "genero": "MIST"},
        {"titulo": "El nombre de la rosa", "autor": "Umberto Eco", "editorial": "Penguin Random House", "genero": "MIST"},
        {"titulo": "El silencio de los corderos", "autor": "Thomas Harris", "editorial": "Alfaguara", "genero": "MIST"},
        {"titulo": "Perdida", "autor": "Gillian Flynn", "editorial": "Alfaguara", "genero": "MIST"},

        # Aventura (AVEN) - 7
        {"titulo": "La isla del tesoro", "autor": "Robert Louis Stevenson", "editorial": "Alianza Editorial", "genero": "AVEN"},
        {"titulo": "Las aventuras de Tom Sawyer", "autor": "Mark Twain", "editorial": "Penguin Random House", "genero": "AVEN"},
        {"titulo": "Moby Dick", "autor": "Herman Melville", "editorial": "Alianza Editorial", "genero": "AVEN"},
        {"titulo": "Viaje al centro de la Tierra", "autor": "Jules Verne", "editorial": "Alianza Editorial", "genero": "AVEN"},
        {"titulo": "Veinte mil leguas de viaje submarino", "autor": "Jules Verne", "editorial": "Seix Barral", "genero": "AVEN"},
        {"titulo": "La vuelta al mundo en ochenta días", "autor": "Jules Verne", "editorial": "Seix Barral", "genero": "AVEN"},
        {"titulo": "El hobbit", "autor": "J.R.R. Tolkien", "editorial": "Planeta", "genero": "AVEN"},
        
        # Terror (TERROR) - 7
        {"titulo": "It", "autor": "Stephen King", "editorial": "Penguin Random House", "genero": "TERROR"},
        {"titulo": "El resplandor", "autor": "Stephen King", "editorial": "Penguin Random House", "genero": "TERROR"},
        {"titulo": "La llamada de Cthulhu", "autor": "H.P. Lovecraft", "editorial": "Alianza Editorial", "genero": "TERROR"},
        {"titulo": "Frankenstein", "autor": "Mary Shelley", "editorial": "Penguin Random House", "genero": "TERROR"},
        {"titulo": "Drácula", "autor": "Bram Stoker", "editorial": "Alianza Editorial", "genero": "TERROR"},
        {"titulo": "El cuervo", "autor": "Edgar Allan Poe", "editorial": "Alianza Editorial", "genero": "TERROR"},
        {"titulo": "Misery", "autor": "Stephen King", "editorial": "Cátedra", "genero": "TERROR"},
        
        # Infantil (INF) - 7
        {"titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "editorial": "Alfaguara", "genero": "INF"},
        {"titulo": "Charlie y la fábrica de chocolate", "autor": "Roald Dahl", "editorial": "Cátedra", "genero": "INF"},
        {"titulo": "Matilda", "autor": "Roald Dahl", "editorial": "Cátedra", "genero": "INF"},
        {"titulo": "Las Brujas", "autor": "Roald Dahl", "editorial": "Cátedra", "genero": "INF"},
        {"titulo": "Harry Potter y la piedra filosofal", "autor": "J.K. Rowling", "editorial": "Seix Barral", "genero": "INF"},
        {"titulo": "Harry Potter y la cámara secreta", "autor": "J.K. Rowling", "editorial": "Seix Barral", "genero": "INF"},
        {"titulo": "Harry Potter y el prisionero de Azkaban", "autor": "J.K. Rowling", "editorial": "Seix Barral", "genero": "INF"},
    ]

    # Crear libros en la base de datos
    for i, libro_data in enumerate(libros_data):
        autor_nombre_completo = libro_data["autor"]
        editorial_nombre = libro_data["editorial"]

        autor = autor_objs.get(autor_nombre_completo)
        editorial = editorial_objs.get(editorial_nombre)

        # Crear autor y editorial si no existen
        if not autor:
            nombre, apellido = autor_nombre_completo.rsplit(" ", 1)
            autor, _ = Autor.objects.get_or_create(nombre=nombre, apellido=apellido, defaults={'nacionalidad': 'Desconocida', 'fechanacimiento': '1900-01-01'})
            autor_objs[autor_nombre_completo] = autor

        if not editorial:
            editorial, _ = Editorial.objects.get_or_create(nombre=editorial_nombre, defaults={'pais': 'Desconocido'})
            editorial_objs[editorial_nombre] = editorial

        Libro.objects.create(
            titulo=libro_data["titulo"],
            autorid=autor,
            editorialid=editorial,
            isbn=f"978-840000{i:04d}",
            aniopublicacion=2000 + (i % 20),
            genero=libro_data["genero"],
            precioventa=round(10.00 + (i % 15) * 1.25, 2),
            stock=20 + (i % 30),
            descripcion=f"Descripción de {libro_data['titulo']}."
        )

    print(f"Se han añadido {len(libros_data)} libros a la base de datos.")


if __name__ == "__main__":
    limpiar_datos()
    poblar_datos()
    print("Proceso de población finalizado.")
