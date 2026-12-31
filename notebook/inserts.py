# notebook/inserts.py
from connect import db

libros = db.libros

libro = {
    'titulo': 'Cien años de soledad',
    'autor': 'Gabriel García Márquez',
    'anio': 1967,
    'categorias': ['novela', 'realismo mágico'],
    'stock': 4
}

# Insert one
res = libros.insert_one(libro)
print('InsertOne id:', res.inserted_id)

# Insert many
docs = [
    {'titulo': 'Don Quijote', 'autor': 'Cervantes', 'anio': 1605, 'categorias': ['clásico'], 'stock': 2},
    {'titulo': 'La ciudad y los perros', 'autor': 'Mario Vargas Llosa', 'anio': 1963, 'categorias': ['novela'], 'stock': 3},
]
res_many = libros.insert_many(docs)
print('InsertMany ids:', res_many.inserted_ids)

# Insertar 20 libros adicionales
def libro_nuevo(titulo, autor, anio, generos, prestado, editorial=None):
    d = {'titulo': titulo, 'autor': autor, 'anio': anio, 'generos': generos, 'prestado': prestado}
    if editorial:
        d['editorial'] = {'nombre': editorial[0], 'pais': editorial[1]}
    return d

libros_nuevos = [
    libro_nuevo('1984', 'George Orwell', 1949, ['distopía', 'ciencia ficción', 'política'], True, ('Secker & Warburg', 'Reino Unido')),
    libro_nuevo('Fahrenheit 451', 'Ray Bradbury', 1953, ['ciencia ficción', 'distopía'], False, ('Ballantine Books', 'EE.UU.')),
    libro_nuevo('El nombre del viento', 'Patrick Rothfuss', 2007, ['fantasía', 'aventura'], True),
    libro_nuevo('Dune', 'Frank Herbert', 1965, ['ciencia ficción', 'política', 'religión'], False, ('Chilton Books', 'EE.UU.')),
    libro_nuevo('Orgullo y prejuicio', 'Jane Austen', 1813, ['romance', 'clásico'], False),
    libro_nuevo('El resplandor', 'Stephen King', 1977, ['terror', 'suspense'], True),
    libro_nuevo('Neuromante', 'William Gibson', 1984, ['ciencia ficción', 'ciberpunk'], False),
    libro_nuevo('Crónicas marcianas', 'Ray Bradbury', 1950, ['ciencia ficción', 'cuentos'], True),
    libro_nuevo('Cien años de soledad', 'Gabriel García Márquez', 1967, ['realismo mágico', 'novela'], False, ('Sudamericana', 'Argentina')),
    libro_nuevo('El código Da Vinci', 'Dan Brown', 2003, ['misterio', 'thriller'], True),
    libro_nuevo('Matar un ruiseñor', 'Harper Lee', 1960, ['drama', 'clásico'], False),
    libro_nuevo('La ladrona de libros', 'Markus Zusak', 2005, ['histórica', 'drama'], True),
    libro_nuevo('Fundación', 'Isaac Asimov', 1951, ['ciencia ficción', 'space opera'], False),
    libro_nuevo('El hobbit', 'J.R.R. Tolkien', 1937, ['fantasía', 'aventura'], True),
    libro_nuevo('Rebelión en la granja', 'George Orwell', 1945, ['satira', 'política', 'clásico'], False),
    libro_nuevo('El perfume', 'Patrick Süskind', 1985, ['histórica', 'drama', 'misterio'], True),
    libro_nuevo('Sapiens: De animales a dioses', 'Yuval Noah Harari', 2011, ['ensayo', 'historia', 'no ficción'], False),
    libro_nuevo('El alquimista', 'Paulo Coelho', 1988, ['filosófica', 'aventura'], True),
    libro_nuevo('Blade Runner (¿Sueñan los androides con ovejas eléctricas?)', 'Philip K. Dick', 1968, ['ciencia ficción', 'filosófica'], False),
    libro_nuevo('Cumbres borrascosas', 'Emily Brontë', 1847, ['romance', 'gótico', 'clásico'], True),
]

resultado = libros.insert_many(libros_nuevos)
print(f"Insertados {len(resultado.inserted_ids)} libros nuevos.")
