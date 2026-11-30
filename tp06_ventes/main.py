"""TP 6 (noté) : analyse des ventes de la semaine avec dictionnaires, ensembles et compréhensions.

Squelette fourni : les données et les signatures sont celles de l'énoncé.
Les corps des fonctions sont à écrire.
"""

type Vente = tuple[
    str, str, str, int, int
]  # (jour, client, article, quantite, prix_unitaire)


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


# Partie A : dictionnaires


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    raise NotImplementedError


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    raise NotImplementedError


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon de ses articles."""
    raise NotImplementedError


# Partie B : ensembles


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    raise NotImplementedError


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    raise NotImplementedError


# Partie C : compréhensions (trois à écrire, chacune en une seule compréhension)

# ventes dont le montant dépasse 3 000 FCFA :
# ensemble des articles vendus :
# dictionnaire article -> prix unitaire :


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    raise NotImplementedError


# Partie D : programme principal


def main() -> None:
    """Affiche les résultats demandés par l'énoncé."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
