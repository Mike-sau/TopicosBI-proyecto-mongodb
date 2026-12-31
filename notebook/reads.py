# notebook/reads.py
from connect import db
from bson.objectid import ObjectId

libros = db.libros

print('\n--- Todos los libros ---')
for doc in libros.find():
    print(doc)

print('\n--- Filtrar por autor ---')
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

print('\n--- Año mayor o igual a 1950 ---')
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

print('\n--- Buscar por ObjectId ---')
_example_id = libros.find_one()['_id']
print(libros.find_one({'_id': _example_id}))
