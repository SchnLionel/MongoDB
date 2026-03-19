from pymongo import MongoClient
from pprint import pprint

client = MongoClient(host="localhost", port=27017, username="datascientest", password="dst123")
db = client["sample"]

# --- 1. MODÈLE IMBRIQUÉ (Embedded) ---
# Toutes les informations sont dans la même collection. Données dupliquées mais lecture rapide.
db.abba_embedded.drop()
embedded_data = [
    {'_id': 1, 'name': 'Gimme Gimme Gimme', 'singer': 'ABBA', 'nationality': 'Swedish', 'lang': 'English'},
    {'_id': 2, 'name': 'Dancing Queen', 'singer': 'ABBA', 'nationality': 'Swedish', 'lang': 'English'},
    {'_id': 3, 'name': 'Money, Money, Money', 'singer': 'ABBA', 'nationality': 'Swedish', 'lang': 'English'}
]
db.abba_embedded.insert_many(embedded_data)

# --- 2. MODÈLE RÉFÉRENCÉ (Referenced) ---
# Séparation des entités. Pas de duplication, mais nécessite plusieurs requêtes ou $lookup.
db.singers.drop()
db.songs.drop()

singer = {
  "_id": 1,
  "name": "ABBA",
  "song_ids": [101, 102, 103],
  "nationality": "Swedish",
  "lang": "English"
}
songs = [
  {"_id": 101, "name": "Gimme Gimme Gimme", "singer_id": 1},
  {"_id": 102, "name": "Dancing Queen", "singer_id": 1},
  {"_id": 103, "name": "Money, Money, Money", "singer_id": 1}
]

db.singers.insert_one(singer)
db.songs.insert_many(songs)

print("--- Modélisation ABBA terminée ---")
print("Collections créées : abba_embedded, singers, songs")

print("\nExemple Imbriqué (Lecture d'un document) :")
pprint(db.abba_embedded.find_one({'_id': 1}))

print("\nExemple Référencé (Chanteur ABBA) :")
pprint(db.singers.find_one({'_id': 1}))
