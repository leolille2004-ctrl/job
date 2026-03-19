import time
from scraper_francetravail import get_jobs as get_france_travail
from scraper_jobijoba import get_jobs as get_jobijoba
from email_sender import send_email
from utils import is_new_job, mark_job_as_seen

def main():
    print("Scan multi-sources...\n")

    all_jobs = []

    # 🔎 récupération des offres
    try:
        all_jobs += get_france_travail()
    except Exception as e:
        print("Erreur France Travail:", e)

    try:
        all_jobs += get_jobijoba()
    except Exception as e:
        print("Erreur Jobijoba:", e)

    print(f"Total offres trouvées : {len(all_jobs)}")

    new_jobs_count = 0

    for job in all_jobs:
        link = job.get("link")

        if not link:
            continue

        # ✅ vérifier si déjà vu
        if not is_new_job(link):
            continue

        title = job.get("title", "Sans titre")
        location = job.get("location", "Non précisée")

        print("\nNOUVELLE OFFRE:")
        print("Titre:", title)
        print("Localisation:", location)
        print("Lien:", link)
        print("-----")

        # 📧 envoi email
        try:
            subject = f"Nouvelle offre : {title}"
            body = f"{title}\n\nLocalisation: {location}\n\nLien: {link}"
            send_email(subject, body)
            print("Email envoyé ✅")
        except Exception as e:
            print("Erreur envoi email:", e)

        # 💾 marquer comme vue
        mark_job_as_seen(link)

        new_jobs_count += 1

    print(f"\nNouvelles offres envoyées : {new_jobs_count}")
    print("Attente...\n")


# 🔁 boucle infinie pour serveur
if __name__ == "__main__":
    while True:
        main()
        time.sleep(1800)  # 30 minutes
