"""Lecture du fichier CSV des ventes."""

import csv
from pathlib import Path

type Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix)


def lire_entier_positif(texte: str, nom_champ: str) -> int:
    """Convertit le texte en entier strictement positif, ou lève ValueError."""
    try:
        valeur = int(texte)
    except ValueError as erreur:
        raise ValueError(f"{nom_champ} illisible : « {texte} »") from erreur
    if valeur <= 0:
        raise ValueError(
            f"{nom_champ} invalide : {valeur} n'est pas strictement positif"
        )
    return valeur


def lire_ventes(chemin: Path) -> tuple[list[Vente], list[str]]:
    """Lit le fichier des ventes et renvoie les ventes valides et les anomalies.

    Chaque anomalie indique le numéro de la ligne fautive dans le fichier.
    """
    ventes: list[Vente] = []
    anomalies: list[str] = []

    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=";")
        for ligne in lecteur:
            try:
                # Une ligne trop courte donne None pour les colonnes manquantes.
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                quantite = lire_entier_positif(ligne["quantite"], "quantité")
                prix = lire_entier_positif(ligne["prix"], "prix")
            except ValueError as erreur:
                anomalies.append(f"ligne {lecteur.line_num} : {erreur}")
            else:
                ventes.append(
                    (ligne["jour"], ligne["client"], ligne["article"], quantite, prix)
                )

    return ventes, anomalies
