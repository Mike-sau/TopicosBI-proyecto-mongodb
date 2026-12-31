# notebook/load_sample.py
import json
from connect import db

with open('data/sample_data.json', encoding='utf-8') as f:
    data = json.load(f)

for nombre, coleccion in [('editores', db.editores), ('libros', db.libros_sample)]:
    coleccion.delete_many({})
    res = coleccion.insert_many(data[nombre])
    print(coleccion.name, 'insertados:', len(res.inserted_ids))

print('\n--- $lookup libros con editores ---')
for doc in db.libros_sample.aggregate([
    {'$lookup': {'from': 'editores', 'localField': 'editor_id', 'foreignField': '_id', 'as': 'editor'}},
    {'$unwind': '$editor'},
    {'$project': {'_id': 0, 'titulo': 1, 'editorial': '$editor.nombre'}}
]):
    print(doc)
