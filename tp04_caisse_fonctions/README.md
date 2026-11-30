# TP 4 - Caisse réorganisée en fonctions

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le programme `main.py` reprend la caisse du TP 3 et la découpe en fonctions documentées et
annotées. Le fichier ne contient plus aucune variable globale en dehors des constantes.

| Fonction | Rôle |
| --- | --- |
| `calculer_taux_remise(montant)` | renvoie 0.10, 0.05 ou 0 selon les seuils |
| `calculer_remise(montant)` | renvoie la remise en francs, arrondie au franc |
| `calculer_frais(net, mode)` | renvoie les frais (1 % du net en paiement mobile) |
| `formater_montant(montant)` | renvoie le montant avec des espaces entre les milliers et « FCFA » |
| `saisir_entier_positif(message)` | redemande tant que l'entier n'est pas strictement positif |
| `saisir_mode_paiement()` | renvoie `"E"`, `"M"` ou `"C"` |
| `afficher_ligne(...)` | affiche une ligne alignée du ticket |
| `afficher_recapitulatif(...)` | affiche le bas du ticket |
| `main()` | enchaîne les appels |

Les fonctions de calcul ne contiennent ni `input` ni `print`. Le fichier se termine par
`if __name__ == "__main__": main()`.

Remarque : comme le demande l'énoncé, `saisir_entier_positif` redemande la valeur invalide, alors
que le TP 3 ignorait l'article. L'affichage du ticket est par ailleurs identique à celui du TP 3.

## Lancer le programme

```bash
uv run main.py
```

## Réponses aux questions

### Question 11 - Essai de `calculer_remise` dans le mode interactif

Commandes lancées depuis le dossier du projet :

```
$ uv run python
>>> from main import calculer_remise
>>> calculer_remise(15000)
0
>>> calculer_remise(30000)
1500
>>> calculer_remise(60000)
6000
```

Les résultats sont ceux attendus : aucune remise sous 20 000 FCFA, 5 % entre 20 000 et 50 000
FCFA (1 500 pour 30 000), 10 % à partir de 50 000 FCFA (6 000 pour 60 000).

Cet essai aurait été impossible avec la version du TP 3. Dans ce TP, le programme était un
script sans fonction : le calcul de la remise n'existait pas comme un morceau réutilisable, et
écrire `import main` aurait lancé tout le programme (saisies comprises) au lieu de simplement
charger du code. Ici, les calculs sont des fonctions qui ne font ni `input` ni `print`, et la
ligne `if __name__ == "__main__":` empêche `main()` de se lancer à l'importation. On peut donc
tester chaque fonction isolément.
