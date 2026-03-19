import json
import os

DATA_FILE = "seen_jobs.json"


def _load_seen_jobs():
    """Charge les jobs déjà vus depuis le fichier"""
    if not os.path.exists(DATA_FILE):
        return set()

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return set(data)
    except Exception:
        return set()


def _save_seen_jobs(seen_jobs):
    """Sauvegarde les jobs vus dans le fichier"""
    with open(DATA_FILE, "w") as f:
        json.dump(list(seen_jobs), f, indent=2)


def is_new_job(job):
    """
    Retourne True si l'offre n'a jamais été vue
    """
    seen_jobs = _load_seen_jobs()
    job_id = job.get("link")

    if not job_id:
        return False

    return job_id not in seen_jobs


def mark_job_as_seen(job):
    """
    Marque une offre comme déjà vue
    """
    seen_jobs = _load_seen_jobs()
    job_id = job.get("link")

    if job_id:
        seen_jobs.add(job_id)
        _save_seen_jobs(seen_jobs)
