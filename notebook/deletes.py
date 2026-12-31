# notebook/deletes.py
from connect import db

libros = db.libros

# delete_one
res = libros.delete_one({'titulo': 'Algún título'})
print('delete_one:', res.deleted_count)

# delete_many (stock = 0)
res2 = libros.delete_many({'stock': {'$lte': 0}})
print('Eliminados:', res2.deleted_count)

# Vaciar colección
res3 = libros.delete_many({})
print('Total eliminados:', res3.deleted_count)
