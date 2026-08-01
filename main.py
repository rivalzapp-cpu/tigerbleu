import os
import json
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
from modules import (
    initial_search,
    social_media_scraper,
    metadata_analyzer,
    report_generator
)

def load_config():
    with open("config.json", "r") as f:
        return json.load(f)

def run_doxing(target_data):
    print("[+] Démarrage du doxing sur :", target_data["name"])

    # 1️⃣ Recherche initiale (emails, téléphones, noms)
    initial_data = initial_search.run(target_data)

    # 2️⃣ Scraping réseaux sociaux & forums
    social_data = social_media_scraper.run(initial_data)

    # 3️⃣ Analyse de métadonnées (images, PDF, etc.)
    metadata_data = metadata_analyzer.run(social_data)

    # 4️⃣ Génération du rapport final
    report_generator.create_report({
        "initial": initial_data,
        "social": social_data,
        "metadata": metadata_data
    })

    print("[+] Rapport généré dans :", os.path.abspath("doxing_report"))

if __name__ == "__main__":
    config = load_config()
    run_doxing(config["target"])
