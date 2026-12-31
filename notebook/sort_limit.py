# notebook/sort_limit.py
from connect import db

libros = db.libros

print('--- Orden por año descendente, saltar 2, limitar 5 ---')
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

count = libros.count_documents({'anio': {'$gte': 1900}})
print('\nCantidad de libros desde 1900:', count)
