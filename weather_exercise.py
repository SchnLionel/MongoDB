import requests
from datetime import datetime
from pymongo import MongoClient
import sys

# --- CONFIGURATION ---
# REMPLACEZ <votre_cle_api_openweathermap> PAR VOTRE CLÉ API RÉELLE
KEY = "<votre_cle_api_openweathermap>"
CITIES = ["courbevoie", "puteaux", "lourdes", "bourg-la-reine"]

client = MongoClient(host="localhost", port=27017, username="datascientest", password="dst123")
sample = client["sample"]
col = sample["weather"]

def make_data(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&units=metric"
    try:
        r = requests.get(url)
        if r.status_code != 200:
            print(f"Erreur pour {city}: {r.json().get('message', 'Erreur inconnue')}")
            return None
        data = r.json()
        clean_data = {i: data[i] for i in ["weather", "main"]}
        clean_data["weather"] = clean_data["weather"][0]
        clean_data["time"] = datetime.now().strftime("%H:%M:%S")
        clean_data["city"] = city
        return clean_data
    except Exception as e:
        print(f"Exception lors de la requête pour {city}: {e}")
        return None

def add_data(cities):
    for city in cities:
        data = make_data(city)
        if data:
            col.insert_one(data)
            print(f"Données insérées avec succès pour {city}")

def run_queries():
    print("\n--- Villes avec temps 'Clear' ---")
    for doc in col.find({"weather.main": "Clear"}, {"_id": 0, "city": 1}):
        print(doc)

    print("\n--- Statistiques par météo (weather.main) ---")
    pipeline = [{"$group": {"_id": "$weather.main", "nb": {"$sum": 1}}}]
    for stat in col.aggregate(pipeline):
        print(stat)

if __name__ == "__main__":
    if KEY == "<votre_cle_api_openweathermap>":
        print("ATTENTION: Vous devez d'abord insérer votre clé API OpenWeatherMap dans le script.")
        sys.exit(1)
        
    print("--- Exécution de l'exercice météo ---")
    add_data(CITIES)
    run_queries()
