"""Calendrier des jalons du projet intégrateur."""

from datetime import date, timedelta

JALONS_EN_SEMAINES = {
    "Lancement": 0,
    "Jalon 1": 2,
    "Jalon 2": 4,
    "Jalon 3": 6,
    "Soutenance": 7,
}


def dates_des_jalons(lancement: date) -> dict[str, date]:
    """Renvoie la date de chaque jalon à partir de la date de lancement."""
    return {
        nom: lancement + timedelta(weeks=semaines)
        for nom, semaines in JALONS_EN_SEMAINES.items()
    }


def jours_restants(echeance: date, aujourdhui: date) -> int:
    """Renvoie le nombre de jours entre aujourd'hui et l'échéance.

    Le résultat est négatif si l'échéance est déjà passée.
    """
    return (echeance - aujourdhui).days
