"""Tirage au sort des groupes."""

import random


def former_groupes(noms: list[str], taille: int) -> list[list[str]]:
    """Mélange les noms et les répartit en groupes de la taille indiquée.

    La liste reçue n'est pas modifiée. Le dernier groupe peut être incomplet.
    """
    melanges = list(noms)
    random.shuffle(melanges)
    return [
        melanges[debut : debut + taille] for debut in range(0, len(melanges), taille)
    ]


def equilibrer(groupes: list[list[str]]) -> list[list[str]]:
    """Fait rejoindre le groupe précédent au membre isolé du dernier groupe.

    Renvoie de nouveaux groupes, sans modifier ceux reçus.
    """
    nouveaux = [list(groupe) for groupe in groupes]
    if len(nouveaux) >= 2 and len(nouveaux[-1]) == 1:
        nouveaux[-2].extend(nouveaux.pop())
    return nouveaux
