import requests
from bs4 import BeautifulSoup

def get_jobs():
    url = "https://fr.indeed.com/jobs?q=dieteticien&l=Pas-de-Calais"

    headers = {
        "User-Agent": "Mozilla/5.0",
	"Accept-Language": "fr-FR,fr;q=0.9"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Erreur Indeed:", response.status_code)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    for card in soup.find_all("a"):
        title = card.get_text(strip=True)

        if "diét" not in title.lower():
            continue

        link = "https://fr.indeed.com" + card.get("href", "")

        jobs.append({
            "title": title,
            "link": link,
            "location": "Pas de Calais"
        })

    return jobs
