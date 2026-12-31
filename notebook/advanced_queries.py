# notebook/advanced_queries.py
from connect import db

libros = db.libros

def mostrar(nombre, cursor):
    print('\n---', nombre, '---')
    for doc in cursor:
        print(doc['titulo'], '-', doc['autor'], doc['anio'])

mostrar('$and implícito', libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}))
mostrar('$or', libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}))
mostrar('$not', libros.find({'anio': {'$not': {'$gte': 2000}}}))
mostrar('$nor', libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}))
