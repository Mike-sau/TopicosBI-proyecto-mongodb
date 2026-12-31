# notebook/indexes_and_perf.py
from connect import db

libros = db.libros

# Índice simple, compuesto, multikey y único
libros.create_index('titulo')
libros.create_index([('autor', 1), ('anio', -1)])
libros.create_index('categorias')
libros.create_index('isbn', unique=True, sparse=True)

print('--- Índices creados ---')
for nombre, info in libros.index_information().items():
    print(nombre, info['key'])

# Eliminar índice
libros.drop_index('titulo_1')

print('\n--- Después de eliminar titulo_1 ---')
for nombre, info in libros.index_information().items():
    print(nombre, info['key'])
