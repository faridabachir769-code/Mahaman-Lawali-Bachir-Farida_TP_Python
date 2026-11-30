"""Suivi du stock d'une boutique : chaque article est un tuple (nom, prix, quantité)."""

type Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)

SEUIL_COMMANDE = 5


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers."""
    return f"{montant:_}".replace("_", " ")


# Partie A : données et affichage


def creer_stock_initial() -> list[Article]:
    """Renvoie un stock de départ de six articles, dont deux presque épuisés."""
    return [
        ("Sucre 1 kg", 850, 40),
        ("Riz 25 kg", 12500, 12),
        ("Huile 5 L", 5200, 3),
        ("Lait en poudre", 2400, 25),
        ("Savon", 300, 4),
        ("Pâtes 500 g", 450, 60),
    ]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes : numéro, nom, prix, quantité, valeur."""
    print(f"{'N°':>3}  {'Article':<16}{'Prix unit.':>12}{'Qté':>6}{'Valeur':>12}")
    print("-" * 51)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        prix_texte = formater_montant(prix)
        valeur_texte = formater_montant(prix * quantite)
        print(f"{numero:>3}  {nom:<16}{prix_texte:>12}{quantite:>6}{valeur_texte:>12}")


# Partie B : calculs (ni input ni print)


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock (somme des prix par les quantités)."""
    total = 0
    for _, prix, quantite in stock:
        total += prix * quantite
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    noms: list[str] = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            noms.append(nom)
    return noms


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite.

    Le stock reçu n'est pas modifié.
    """
    return sorted(stock, key=lambda article: article[1] * article[2], reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (casse ignorée), ou None."""
    for position, article in enumerate(stock):
        if article[0].lower() == nom.lower():
            return position
    return None


# Partie C : modifications


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article à la fin du stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue en place.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité en stock de l'article vendu et renvoie True.

    Renvoie False, sans rien modifier, si l'article est inconnu, si la quantité
    demandée n'est pas strictement positive ou si le stock est insuffisant.
    Modifie la liste reçue en place : le tuple de l'article est remplacé par un
    nouveau tuple, car un tuple ne peut pas être modifié.
    """
    position = chercher(stock, nom)
    if position is None or quantite <= 0:
        return False
    nom_article, prix, disponible = stock[position]
    if quantite > disponible:
        return False
    stock[position] = (nom_article, prix, disponible - quantite)
    return True


# Partie D : programme principal


def saisir_entier(message: str, minimum: int) -> int:
    """Demande un entier supérieur ou égal à minimum, jusqu'à saisie valide."""
    while True:
        texte = input(message).strip()
        if texte.isdigit() and int(texte) >= minimum:
            return int(texte)
        print(f"Saisie invalide : tapez un entier supérieur ou égal à {minimum}.")


def main() -> None:
    """Affiche le menu du stock en boucle jusqu'à ce que l'utilisateur quitte."""
    stock = creer_stock_initial()
    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
                total = formater_montant(valeur_totale(stock))
                print(f"Valeur totale du stock : {total} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                noms = articles_a_commander(stock, SEUIL_COMMANDE)
                if noms:
                    print(f"À commander (quantité inférieure à {SEUIL_COMMANDE}) :")
                    for nom in noms:
                        print(f"  - {nom}")
                else:
                    print("Aucun article à commander.")
            case "4":
                nom = input("Nom de l'article vendu : ").strip()
                quantite = saisir_entier("Quantité vendue : ", 1)
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente refusée : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                if not nom:
                    print("Le nom ne peut pas être vide.")
                elif chercher(stock, nom) is not None:
                    print("Cet article existe déjà.")
                else:
                    prix = saisir_entier("Prix unitaire (FCFA) : ", 1)
                    quantite = saisir_entier("Quantité en stock : ", 0)
                    ajouter_article(stock, (nom, prix, quantite))
                    print("Article ajouté.")
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")


if __name__ == "__main__":
    main()
