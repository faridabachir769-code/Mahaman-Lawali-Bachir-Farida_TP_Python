# Caisse : saisie de plusieurs articles, remise selon le montant, mode de paiement.

# Seuils et taux (constantes)
SEUIL_REMISE_FORTE = 50_000
SEUIL_REMISE_MOYENNE = 20_000
TAUX_REMISE_FORTE = 0.10
TAUX_REMISE_MOYENNE = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 48

montant_total = 0
nombre_articles = 0

print("=" * LARGEUR)
print("CAISSE - saisie des articles (nom vide pour terminer)")
print("=" * LARGEUR)

# Partie A : saisie des articles. On ne sait pas combien d'articles seront saisis :
# la boucle s'arrête quand l'utilisateur valide un nom vide.
while True:
    nom = input("Nom de l'article : ").strip()
    if not nom:
        break
    prix_unitaire = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))

    if prix_unitaire <= 0 or quantite <= 0:
        print(
            "Le prix et la quantité doivent être strictement positifs : article ignoré."
        )
        continue

    montant = prix_unitaire * quantite
    montant_total += montant
    nombre_articles += 1

    prix_texte = f"{prix_unitaire:_}".replace("_", " ") + " FCFA"
    montant_texte = f"{montant:_}".replace("_", " ") + " FCFA"
    print(f"{nom:<16}{quantite:>5}{prix_texte:>13}{montant_texte:>14}")

if nombre_articles == 0:
    print("Aucun article saisi : pas de ticket à établir.")
else:
    # Partie B : remise selon le montant total
    if montant_total >= SEUIL_REMISE_FORTE:
        taux_remise = TAUX_REMISE_FORTE
    elif montant_total >= SEUIL_REMISE_MOYENNE:
        taux_remise = TAUX_REMISE_MOYENNE
    else:
        taux_remise = 0
    remise = round(montant_total * taux_remise)
    net = montant_total - remise

    # Partie C : mode de paiement (E, M ou C, en majuscule ou en minuscule)
    while True:
        mode = input("Mode de paiement (E = espèces, M = mobile, C = crédit) : ")
        mode = mode.strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide : tapez E, M ou C.")

    frais = 0
    match mode:
        case "E":
            pass  # espèces : rien ne change
        case "M":
            frais = round(net * TAUX_FRAIS_MOBILE)
        case "C":
            print("Le montant est inscrit au cahier du client.")

    net_a_payer = net + frais

    # Récapitulatif
    pourcentage = round(taux_remise * 100)
    brut_texte = f"{montant_total:_}".replace("_", " ") + " FCFA"
    remise_texte = f"{remise:_}".replace("_", " ") + " FCFA"
    frais_texte = f"{frais:_}".replace("_", " ") + " FCFA"
    net_texte = f"{net_a_payer:_}".replace("_", " ") + " FCFA"

    print("-" * LARGEUR)
    print(f"{'Articles saisis':<24}{nombre_articles:>24}")
    print(f"{'Montant brut':<24}{brut_texte:>24}")
    print(f"{f'Remise ({pourcentage} %)':<24}{remise_texte:>24}")
    if mode == "M":
        print(f"{'Frais paiement mobile':<24}{frais_texte:>24}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<24}{net_texte:>24}")
    print("=" * LARGEUR)
