# TP 1 - Prise en main de Python

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Ce projet contient le script `main.py` de la partie C : il range dans des variables le nom d'un
module et trois notes (contrôle continu, projet, examen), puis affiche la moyenne pondérée
(20 %, 20 %, 60 %) et indique si le module est validé.

## Lancer le programme

```bash
uv run main.py
```

Résultat attendu :

```
Module : Programmation Python
Moyenne pondérée : 13.2
Module validé
```

## Réponses aux questions

### Question 2 - Installation (partie A)

Résultat des deux commandes sur ma machine :

```
$ uv --version
(coller ici le résultat de la commande)

$ uv python list --only-installed
(coller ici le résultat de la commande)
```

### Résultats du mode interactif (partie B)

| Calcul | Expression | Résultat |
| --- | --- | --- |
| Secondes dans une année de 365 jours | `365 * 24 * 3600` | 31 536 000 |
| Quotient de 2027 par 12 | `2027 // 12` | 168 |
| Reste de 2027 par 12 | `2027 % 12` | 11 |
| 2 puissance 64 | `2 ** 64` | 18 446 744 073 709 551 616 |

### Question 4 - 2 puissance 64 dans un `unsigned long` de 64 bits

Non. La plus grande valeur d'un `unsigned long` de 64 bits est 2^64 - 1, soit
18 446 744 073 709 551 615. La valeur 2^64 est donc trop grande d'une unité : en C, il y aurait
un débordement et le résultat reviendrait à 0. En Python, les entiers n'ont pas de taille
maximale, donc `2 ** 64` s'affiche correctement.

### Question 5 - Guillemet fermant oublié

Pour `print("As-Salamou Aleykoum !)`, Python signale une **SyntaxError** (faute de grammaire) :

```
SyntaxError: unterminated string literal (detected at line 1)
```

Elle est détectée avant toute exécution : rien n'est affiché.

### Question 10 - Provoquer des erreurs (partie D)

| Erreur provoquée | Modification de `main.py` | Dernière ligne du message | Ligne indiquée |
| --- | --- | --- | --- |
| `SyntaxError` | parenthèse fermante supprimée au `print` du nom du module | `SyntaxError: '(' was never closed` | 9 |
| `IndentationError` | retrait supprimé sous le `if` | `IndentationError: expected an indented block after 'if' statement on line 11` | 12 |
| `NameError` | `moyenne` écrit `moyene` dans le `print` | `NameError: name 'moyene' is not defined. Did you mean: 'moyenne'?` | 10 |

Chaque erreur a été corrigée en rétablissant la ligne d'origine. Les erreurs de syntaxe et
d'indentation empêchent tout le programme de démarrer ; le `NameError` n'apparaît qu'à
l'exécution de la ligne fautive, après l'affichage de la première ligne.
