import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://candidat.francetravail.fr/offres/recherche"


def get_jobs():
    params = {
        "motsCles": "diététicien",
        "lieux": "62",
        "rayon": "50",
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(BASE_URL, params=params, headers=headers)

    if response.status_code != 200:
        print("Erreur HTTP:", response.status_code)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    # Sélection des liens d'offres
    for a in soup.find_all("a", href=True):
        text = a.get_text(strip=True)

        if not text:
            continue

        if "diététicien" not in text.lower():
            continue

        href = a["href"]

        if not href.startswith("http"):
            href = urljoin("https://candidat.francetravail.fr", href)

        jobs.append({
            "title": text,
            "link": href,
	    "location": "Non précisée"
        })

    return jobs
