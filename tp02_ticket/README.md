# TP 2 - Ticket de caisse

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le programme `main.py` imprime le ticket d'une vente (un seul article) pour la boutique
« Alimentation Al Baraka » : saisie, calcul du montant brut, de la remise de 5 % et du net à
payer, puis affichage aligné sur 36 caractères avec une espace comme séparateur de milliers.

## Lancer le programme

```bash
uv run main.py
```

Exemple d'exécution avec « oumarou ali aboubakr », « sucre 1 kg », 850 et 6 :

```
====================================
       ALIMENTATION AL BARAKA
====================================
Client : Oumarou Ali Aboubakr
------------------------------------
Article            : SUCRE 1 KG
Prix unitaire      :       850 FCFA
Quantité           :         6
Montant brut       :     5 100 FCFA
Remise (5 %)       :       255 FCFA
------------------------------------
NET À PAYER        :     4 845 FCFA
====================================
  Jazakoumoullahou Khayran !
```

## Choix de calcul

La remise est calculée avec `round(montant_brut * TAUX_REMISE)`. La fonction `round()` renvoie un
entier arrondi au franc le plus proche, alors que `/` donnerait un nombre réel et que `int()`
tronquerait la partie décimale au lieu de l'arrondir.

## Réponses aux questions

### Question 5 - Saisie de 850,5 pour le prix

Le programme s'arrête à la ligne 10 avec :

```
ValueError: invalid literal for int() with base 10: '850,5'
```

`int()` sait convertir seulement un texte qui représente un entier. Le texte `'850,5'` contient une
virgule, ce qui n'est pas la forme d'un entier : la conversion échoue. Il en serait de même avec
`850.5`. Pour accepter un prix décimal, il faudrait utiliser `float()` après avoir remplacé la
virgule par un point.

### Question 6 - Quantité sans la conversion `int(...)`

Le programme ne s'arrête pas à la ligne 14 (`montant_brut = prix_unitaire * quantite`). Avec
`quantite = "6"`, l'expression `850 * "6"` est valide en Python : elle répète le texte `"6"`
850 fois et donne une chaîne de 850 caractères. Le calcul n'a pas le sens voulu, mais Python
ne détecte aucune erreur.

Le programme s'arrête à la ligne suivante qui mélange réellement les types, la ligne 17
(`remise = round(montant_brut * TAUX_REMISE)`) :

```
TypeError: can't multiply sequence by non-int of type 'float'
```

Python n'a pas pu multiplier une chaîne par un nombre réel. Le typage est dynamique (le type est
vérifié à l'exécution, opération par opération) mais fort (Python ne convertit pas
automatiquement une chaîne en nombre). La conversion `int(...)` a été remise après l'essai.

### Question 7 (partie D, question 3) - Séparateur de milliers

L'affichage utilise `f"{montant:_}".replace("_", " ")`, qui donne par exemple `5 100`.
