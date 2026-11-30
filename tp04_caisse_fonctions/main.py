"""Caisse : même programme que le TP 3, réorganisé en fonctions."""

SEUIL_REMISE_FORTE = 50_000
SEUIL_REMISE_MOYENNE = 20_000
TAUX_REMISE_FORTE = 0.10
TAUX_REMISE_MOYENNE = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 48


# Partie A : fonctions de calcul (ni input ni print)


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise (0.10, 0.05 ou 0) selon le montant total."""
    if montant >= SEUIL_REMISE_FORTE:
        return TAUX_REMISE_FORTE
    if montant >= SEUIL_REMISE_MOYENNE:
        return TAUX_REMISE_MOYENNE
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs, arrondie au franc, pour un montant total."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais de paiement : 1 % du net en paiement mobile, 0 sinon."""
    if mode == "M":
        return round(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


# Partie B : fonctions de saisie et d'affichage


def saisir_entier_positif(message: str) -> int:
    """Demande un entier strictement positif et redemande tant qu'il est invalide."""
    while True:
        texte = input(message).strip()
        if texte.isdigit() and int(texte) > 0:
            return int(texte)
        print("Saisie invalide : tapez un entier strictement positif.")


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C" (en majuscule)."""
    while True:
        mode = input("Mode de paiement (E = espèces, M = mobile, C = crédit) : ")
        mode = mode.strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide : tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket : article, quantité, prix, montant."""
    prix_texte = formater_montant(prix_unitaire)
    montant_texte = formater_montant(quantite * prix_unitaire)
    print(f"{article:<16}{quantite:>5}{prix_texte:>13}{montant_texte:>14}")


def afficher_recapitulatif(
    nombre_articles: int, montant_brut: int, remise: int, frais: int, net_a_payer: int
) -> None:
    """Affiche le bas du ticket : totaux, remise, frais éventuels et net à payer."""
    pourcentage = round(calculer_taux_remise(montant_brut) * 100)
    print("-" * LARGEUR)
    print(f"{'Articles saisis':<24}{nombre_articles:>24}")
    print(f"{'Montant brut':<24}{formater_montant(montant_brut):>24}")
    print(f"{f'Remise ({pourcentage} %)':<24}{formater_montant(remise):>24}")
    if frais > 0:
        print(f"{'Frais paiement mobile':<24}{formater_montant(frais):>24}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<24}{formater_montant(net_a_payer):>24}")
    print("=" * LARGEUR)


# Partie C : programme principal


def main() -> None:
    """Enchaîne la saisie des articles, les calculs, le paiement et l'affichage."""
    montant_total = 0
    nombre_articles = 0

    print("=" * LARGEUR)
    print("CAISSE - saisie des articles (nom vide pour terminer)")
    print("=" * LARGEUR)

    while True:
        nom = input("Nom de l'article : ").strip()
        if not nom:
            break
        prix_unitaire = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix_unitaire)
        montant_total += prix_unitaire * quantite
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi : pas de ticket à établir.")
        return

    remise = calculer_remise(montant_total)
    net = montant_total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    if mode == "C":
        print("Le montant est inscrit au cahier du client.")
    afficher_recapitulatif(nombre_articles, montant_total, remise, frais, net + frais)


if __name__ == "__main__":
    main()
