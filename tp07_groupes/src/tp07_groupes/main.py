"""Programme principal : groupes du projet et calendrier des jalons."""

import sys
from datetime import date

from tp07_groupes.calendrier import dates_des_jalons, jours_restants
from tp07_groupes.tirage import equilibrer, former_groupes

ETUDIANTS = [
    "Adam Moussa Salima",
    "Issoufou Mamane Falmata",
    "Mahamadou Bizo Hassana",
    "Moctar Saley Maïchatou",
    "Moussa Daouda Chamsiya",
    "Zakara Karidio Roukayatou",
    "Abdou Issakou Mohamed",
    "Amadou Bouzou Laminou",
    "Midou Hima Moustapha",
    "Oumarou Ali Aboubakr",
    "Zakou Mounkaïla Khaled",
    "Djibril Tegama Mohamed",
    "Abarchi Salifou Ousmane",
    "Mourtala Agali Abdoulaye",
]
JOURS = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche")
TAILLE_PAR_DEFAUT = 3
DATE_LANCEMENT = date(2026, 12, 14)


def lire_taille() -> int | None:
    """Lit la taille des groupes dans la ligne de commande (3 par défaut).

    Renvoie None si l'argument n'est pas un entier strictement positif.
    """
    if len(sys.argv) < 2:
        return TAILLE_PAR_DEFAUT
    if sys.argv[1].isdigit() and int(sys.argv[1]) > 0:
        return int(sys.argv[1])
    return None


def afficher_groupes(groupes: list[list[str]]) -> None:
    """Affiche les groupes numérotés."""
    for numero, groupe in enumerate(groupes, start=1):
        print(f"Groupe {numero} : {', '.join(groupe)}")


def afficher_calendrier(lancement: date, aujourdhui: date) -> None:
    """Affiche chaque jalon avec son jour de la semaine et les jours restants."""
    for nom, jour in dates_des_jalons(lancement).items():
        restants = jours_restants(jour, aujourdhui)
        if restants >= 0:
            precision = f"dans {restants} jour(s)"
        else:
            precision = f"passé depuis {-restants} jour(s)"
        print(f"{nom:<11}: {JOURS[jour.weekday()]} {jour:%d/%m/%Y} ({precision})")


def main() -> None:
    """Forme les groupes, les affiche, puis affiche le calendrier des jalons."""
    taille = lire_taille()
    if taille is None:
        print("Usage : uv run groupes [taille]  (taille : entier strictement positif)")
        return

    print(f"Groupes de {taille} étudiant(s)")
    afficher_groupes(equilibrer(former_groupes(ETUDIANTS, taille)))
    print()
    print("Calendrier des jalons")
    afficher_calendrier(DATE_LANCEMENT, date.today())


if __name__ == "__main__":
    main()
