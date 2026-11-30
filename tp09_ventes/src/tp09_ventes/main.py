"""Programme principal : lecture des ventes, calculs et écriture des résultats."""

from pathlib import Path

from tp09_ventes.calculs import (
    chiffre_par_article,
    chiffre_par_client,
    chiffre_par_jour,
)
from tp09_ventes.ecriture import (
    ecrire_chiffre_par_jour,
    ecrire_rapport,
    ecrire_resume,
)
from tp09_ventes.lecture import lire_ventes

FICHIER_VENTES = Path("donnees") / "ventes.csv"
DOSSIER_SORTIES = Path("sorties")


def main() -> int:
    """Enchaîne lecture, calculs et écritures ; renvoie le code de retour (0 ou 1)."""
    try:
        ventes, anomalies = lire_ventes(FICHIER_VENTES)
    except FileNotFoundError:
        print(f"Fichier des ventes introuvable : {FICHIER_VENTES}")
        print("Lancez le programme depuis la racine du projet.")
        return 1

    par_article = chiffre_par_article(ventes)
    par_client = chiffre_par_client(ventes)
    par_jour = chiffre_par_jour(ventes)
    total = sum(par_article.values())

    DOSSIER_SORTIES.mkdir(exist_ok=True)
    rapport = DOSSIER_SORTIES / "rapport.txt"
    resume = DOSSIER_SORTIES / "resume.json"
    csv_jours = DOSSIER_SORTIES / "chiffre_par_jour.csv"
    ecrire_rapport(rapport, par_article, total, anomalies)
    ecrire_resume(resume, len(ventes), total, par_article, par_client, par_jour)
    ecrire_chiffre_par_jour(csv_jours, par_jour)

    print(f"{len(ventes)} vente(s) lue(s), {len(anomalies)} anomalie(s).")
    print("Fichiers écrits :")
    for fichier in (rapport, resume, csv_jours):
        print(f"  - {fichier}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
