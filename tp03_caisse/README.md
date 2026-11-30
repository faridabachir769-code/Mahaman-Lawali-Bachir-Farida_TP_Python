# TP 3 - Caisse avec plusieurs articles

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le programme `main.py` gère une caisse : saisie en boucle des articles (nom vide pour terminer),
remise selon le montant total, choix du mode de paiement avec `match`, puis récapitulatif.

- Articles : un prix ou une quantité négatif ou nul affiche un message et l'article est ignoré.
- Remise : 10 % à partir de 50 000 FCFA, 5 % à partir de 20 000 FCFA, sinon aucune
  (seuils et taux définis en constantes).
- Paiement : `E` espèces (rien ne change), `M` paiement mobile (frais de 1 % ajoutés au net),
  `C` crédit (le montant est inscrit au cahier du client). La lettre est acceptée en
  minuscule ou en majuscule.

## Lancer le programme

```bash
uv run main.py
```

Exemple (deux articles, paiement mobile) :

```
Sucre 1 kg          6     850 FCFA    5 100 FCFA
Riz 25 kg           2  12 500 FCFA   25 000 FCFA
------------------------------------------------
Articles saisis                                2
Montant brut                         30 100 FCFA
Remise (5 %)                          1 505 FCFA
Frais paiement mobile                   286 FCFA
------------------------------------------------
NET À PAYER                          28 881 FCFA
================================================
```

## Réponses aux questions

### Question 7 - `while` ou `for` pour la saisie des articles ?

J'ai utilisé une boucle `while True` avec un `break`. On ne sait pas à l'avance combien d'articles
seront saisis : la boucle doit continuer jusqu'à ce que l'utilisateur valide un nom vide. Une
boucle `for` convient quand on connaît d'avance ce que l'on parcourt.

### Question 8 - Nom vide dès le premier article

Le `break` se produit tout de suite, donc `nombre_articles` reste à 0. Sans précaution, le
programme demanderait quand même un mode de paiement et afficherait un récapitulatif à 0 FCFA,
ce qui n'a pas de sens. Le programme teste donc `nombre_articles == 0` : il affiche
« Aucun article saisi : pas de ticket à établir. » et se termine sans récapitulatif.

## Limite connue

Une saisie qui n'est pas un nombre entier pour le prix ou la quantité arrête le programme
(`ValueError`). La gestion des exceptions est étudiée au chapitre 8.
