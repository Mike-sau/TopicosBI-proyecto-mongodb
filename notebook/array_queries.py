# notebook/array_queries.py
from connect import db

libros = db.libros

def mostrar(nombre, filtro):
    print('\n---', nombre, '---')
    docs = list(libros.find(filtro))
    if not docs:
        print('Sin resultados')
    for doc in docs:
        print(doc['titulo'], doc['anio'])

mostrar('$all', {'categorias': {'$all': ['novela', 'historia']}})
mostrar('$size', {'categorias': {'$size': 2}})
mostrar('$elemMatch', {'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}})
mostrar('Embebido (guía)', {'editor.nombre': 'Santillana'})
mostrar('Embebido (nuestros datos)', {'editorial.nombre': 'Sudamericana'})
mostrar('$regex', {'titulo': {'$regex': '^La', '$options': 'i'}})
