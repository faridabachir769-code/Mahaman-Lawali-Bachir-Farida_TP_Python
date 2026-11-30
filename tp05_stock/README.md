# TP 5 - Suivi du stock

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le programme `main.py` suit le stock d'une boutique. Chaque article est un tuple
`(nom, prix_unitaire, quantite)` et le stock est une liste de ces tuples. Le nom de type
`Article` est défini avec l'instruction `type`.

| Fonction | Rôle |
| --- | --- |
| `creer_stock_initial()` | renvoie six articles, dont deux avec une quantité inférieure à 5 |
| `afficher_stock(stock)` | affiche le stock en colonnes alignées (n°, nom, prix, quantité, valeur) |
| `valeur_totale(stock)` | renvoie la valeur de tout le stock |
| `articles_a_commander(stock, seuil)` | renvoie les noms des articles sous le seuil |
| `trier_par_valeur(stock)` | renvoie une nouvelle liste triée par valeur décroissante |
| `chercher(stock, nom)` | renvoie la position de l'article (casse ignorée) ou `None` |
| `ajouter_article(stock, article)` | ajoute l'article sauf si le nom existe déjà |
| `vendre(stock, nom, quantite)` | diminue la quantité et renvoie `True`, sinon renvoie `False` |
| `main()` | menu en boucle |

## Lancer le programme

```bash
uv run main.py
```

## Réponses aux questions

### Question 8 - Mettre à jour la quantité d'un tuple

Un tuple ne peut pas être modifié. On construit donc un **nouveau tuple** avec la quantité
diminuée, puis on le range à la place de l'ancien dans la liste, qui, elle, est modifiable :

```python
nom_article, prix, disponible = stock[position]
stock[position] = (nom_article, prix, disponible - quantite)
```

### Question 10 - `sort` ou `sorted` dans `trier_par_valeur` ?

J'ai utilisé `sorted`, qui renvoie une nouvelle liste triée et laisse la liste d'origine
intacte. Avec `stock.sort(...)`, la méthode aurait trié la liste reçue en place, donc modifié le
stock de l'appelant, et elle renvoie `None` : la fonction n'aurait pas pu renvoyer la nouvelle
liste demandée.

### Question 11 - `vendre` modifie-t-elle la liste reçue ?

Oui. Lorsque la vente réussit, `vendre` remplace un élément de la liste reçue : elle la modifie
en place. Sa docstring l'indique : « Modifie la liste reçue en place : le tuple de l'article est
remplacé par un nouveau tuple, car un tuple ne peut pas être modifié. » Quand elle renvoie
`False`, elle ne modifie rien.
