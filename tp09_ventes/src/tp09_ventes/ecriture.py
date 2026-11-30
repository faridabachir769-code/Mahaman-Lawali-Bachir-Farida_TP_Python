"""Écriture des fichiers de résultats."""

import csv
import json
from datetime import date
from pathlib import Path


def _espaces(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers."""
    return f"{montant:_}".replace("_", " ")


def ecrire_rapport(
    chemin: Path, par_article: dict[str, int], total: int, anomalies: list[str]
) -> None:
    """Écrit rapport.txt : chiffre par article (décroissant), total, anomalies.

    Le fichier est réécrit à chaque appel (mode "w") : il n'est jamais cumulé.
    """
    classement = sorted(
        par_article.items(), key=lambda element: element[1], reverse=True
    )
    with chemin.open("w", encoding="utf-8") as fichier:
        fichier.write("RAPPORT DES VENTES\n")
        fichier.write("=" * 34 + "\n")
        fichier.write("Chiffre d'affaires par article\n")
        for article, montant in classement:
            fichier.write(f"  {article:<14}{_espaces(montant):>14} FCFA\n")
        fichier.write("-" * 34 + "\n")
        fichier.write(f"  {'Total général':<14}{_espaces(total):>14} FCFA\n")
        fichier.write("\n")
        fichier.write(f"Anomalies ({len(anomalies)})\n")
        for anomalie in anomalies:
            fichier.write(f"  {anomalie}\n")


def ecrire_resume(
    chemin: Path,
    nombre_ventes: int,
    total: int,
    par_article: dict[str, int],
    par_client: dict[str, int],
    par_jour: dict[str, int],
) -> None:
    """Écrit resume.json : date du jour (ISO), nombre de ventes, totaux et chiffres."""
    resume = {
        "date": date.today().isoformat(),
        "nombre_ventes_valides": nombre_ventes,
        "total_general": total,
        "chiffre_par_article": par_article,
        "chiffre_par_client": par_client,
        "chiffre_par_jour": par_jour,
    }
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(resume, fichier, ensure_ascii=False, indent=2)


def ecrire_chiffre_par_jour(chemin: Path, par_jour: dict[str, int]) -> None:
    """Écrit chiffre_par_jour.csv avec le point-virgule comme séparateur."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier, delimiter=";")
        ecrivain.writerow(["jour", "chiffre_affaires"])
        for jour, montant in par_jour.items():
            ecrivain.writerow([jour, montant])
