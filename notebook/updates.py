# notebook/updates.py
from connect import db
from pymongo import UpdateOne

libros = db.libros

# update_one
res = libros.update_one({'titulo': 'Don Quijote'}, {'$inc': {'stock': 1}})
print('update_one:', res.matched_count, res.modified_count)

# update_many
res2 = libros.update_many({}, {'$set': {'disponible': True}})
print('update_many:', res2.matched_count, res2.modified_count)

# replace_one
nuevo = {'titulo': 'Don Quijote - edición nueva', 'autor': 'Cervantes', 'anio': 1605}
res3 = libros.replace_one({'titulo': 'Don Quijote'}, nuevo)
print('replace_one:', res3.matched_count, res3.modified_count)

# bulk_write
res4 = libros.bulk_write([UpdateOne({'titulo': '1984'}, {'$set': {'stock': 5}})])
print('bulk_write:', res4.matched_count, res4.modified_count)
