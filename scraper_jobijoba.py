import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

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

        # ❌ ignorer si vide
        if not title:
            continue

        # ❌ ignorer menus / catégories
        if "/fr/emploi/" in href and href.count("/") <= 3:
            continue

        # ❌ ignorer liens trop courts (souvent catégories)
        if len(href) < 20:
            continue

        # ✅ filtrer uniquement URLs plausibles d'offres
        if "dieteticien" not in title.lower():
            continue

        # construction URL complète
        if not href.startswith("http"):
            href = urljoin(BASE_URL, href)

        jobs.append({
            "title": title,
            "link": href,
            "location": "Non précisée"
        })

    # 🔥 suppression doublons
    unique_jobs = []
    seen = set()

    for job in jobs:
        if job["link"] not in seen:
            seen.add(job["link"])
            unique_jobs.append(job)

    return unique_jobs
