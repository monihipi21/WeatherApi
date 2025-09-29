import requests
import csv
from datetime import datetime
import time

CITIES = ["Paris,France", "London,UK", "Dublin,Ireland"]
API_KEY = "3d1f586c99e24dde828201152251409"
FILENAME = "pogoda.csv"

def get_weather(city, api_key):
    data = requests.get(f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}").json()
    current = data['current']
    return {
        'datetime': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'city': city,
        'temp_c': current['temp_c'],
        'temp_f': current['temp_f'],
        'humidity': current['humidity'],
        'condition': current['condition']['text']
    }

def save_to_csv(weather, filename):
    with open(filename, 'a', newline='') as f:
        fieldnames = ['datetime', 'city', 'temp_c', 'temp_f', 'humidity', 'condition']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if f.tell() == 0:
            writer.writeheader()
        writer.writerow(weather)

def basic_stats(filename):
    temps = []
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                temps.append(float(row['temp_c']))
            except ValueError:
                # np. jeśli wiersz nie zawiera liczby, pomijamy
                continue
    if temps:
        print("Średnia temp C:", sum(temps)/len(temps), "Min:", min(temps), "Max:", max(temps))
    else:
        print("Brak danych do analizy.")

# Główna logika
while True:              # nieskończona pętla, program będzie działał w kółko
    for city in CITIES:   # pobieranie danych dla każdego miasta
        weather = get_weather(city, API_KEY)
        save_to_csv(weather, FILENAME)
        print("Zapisano:", weather)
    time.sleep(3600)  
