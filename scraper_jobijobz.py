import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.jobijoba.com"


def get_jobs():
    jobs = []

    url = "https://www.jobijoba.com/fr/emploi/dieteticien"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Erreur Jobijoba:", response.status_code)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    for a in soup.find_all("a", href=True):

        href = a["href"]
        title = a.get_text(strip=True)

        # ❌ ignorer les liens vides ou menus
        if not title:
            continue

        # ❌ ignorer les catégories génériques
        if "/fr/emploi/" in href and len(href.split("/")) <= 4:
            continue

        # ✅ garder seulement les vraies offres (souvent plus longues)
        if "/offre" in href or "/job" in href or "emploi" in href and "dieteticien" in href.lower():
            if not href.startswith("http"):
                href = BASE_URL + href

            jobs.append({
                "title": title,
                "link": href,
                "location": "Non précisée"
            })

    return jobs
