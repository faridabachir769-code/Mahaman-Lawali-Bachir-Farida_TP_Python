# Ticket de caisse d'une boutique d'alimentation générale (un seul article par vente).

NOM_BOUTIQUE = "Alimentation Al Baraka"
TAUX_REMISE = 0.05  # remise accordée aux clients fidèles : 5 %
LARGEUR = 36

# Partie A : saisie
client = input("Nom du client : ").strip().title()
article = input("Nom de l'article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

# Partie B : calculs
montant_brut = prix_unitaire * quantite
# round() renvoie un entier arrondi au franc le plus proche. L'opérateur / donnerait un
# réel, et int() tronquerait la partie décimale au lieu de l'arrondir.
remise = round(montant_brut * TAUX_REMISE)
net_a_payer = montant_brut - remise

# Montants avec une espace comme séparateur de milliers (ex. 5 100)
prix_texte = f"{prix_unitaire:_}".replace("_", " ")
brut_texte = f"{montant_brut:_}".replace("_", " ")
remise_texte = f"{remise:_}".replace("_", " ")
net_texte = f"{net_a_payer:_}".replace("_", " ")
pourcentage = round(TAUX_REMISE * 100)

# Partie C : affichage du ticket
print("=" * LARGEUR)
print(f"{NOM_BOUTIQUE.upper():^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<19}: {article}")
print(f"{'Prix unitaire':<19}:{prix_texte:>10} FCFA")
print(f"{'Quantité':<19}:{quantite:>10}")
print(f"{'Montant brut':<19}:{brut_texte:>10} FCFA")
print(f"{f'Remise ({pourcentage} %)':<19}:{remise_texte:>10} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<19}:{net_texte:>10} FCFA")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")
