# notebook/aggregation_examples.py
from connect import db

libros = db.libros

def mostrar(nombre, pipeline):
    print('\n---', nombre, '---')
    for doc in libros.aggregate(pipeline):
        print(doc)

mostrar('1) Libros por autor', [
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
])

mostrar('2) Libros por categoría', [
    {'$unwind': '$categorias'},
    {'$group': {'_id': '$categorias', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
])

mostrar('3) $lookup con editores', [
    {'$lookup': {'from': 'editores', 'localField': 'editor_id',
                 'foreignField': '_id', 'as': 'editor_info'}},
    {'$unwind': {'path': '$editor_info', 'preserveNullAndEmptyArrays': True}},
    {'$project': {'titulo': 1, 'editor_info.nombre': 1}}
])
