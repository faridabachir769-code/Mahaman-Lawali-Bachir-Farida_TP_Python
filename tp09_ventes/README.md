# TP 9 - Ventes : lecture CSV, calculs et rapports

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le programme lit `donnees/ventes.csv`, signale les lignes fautives, calcule les chiffres
d'affaires et écrit trois fichiers dans le dossier `sorties/` (créé par le programme).

## Organisation

```
donnees/ventes.csv           données (3 lignes fautives : lignes 6, 9 et 12)
sorties/                     fichiers produits par le programme
    rapport.txt              chiffre par article (décroissant), total, anomalies
    resume.json              date ISO, nombre de ventes, total, trois chiffres
    chiffre_par_jour.csv     chiffre d'affaires par jour (séparateur ;)
src/tp09_ventes/
    lecture.py               lire_ventes
    calculs.py               chiffre_par_article, chiffre_par_client, chiffre_par_jour
    ecriture.py              ecrire_rapport, ecrire_resume, ecrire_chiffre_par_jour
    main.py                  programme principal
```

## Lancer le programme

À lancer depuis la **racine du projet** :

```bash
uv sync
uv run ventes
```

Résultat : `8 vente(s) lue(s), 3 anomalie(s).` Si `donnees/ventes.csv` est introuvable, le
programme affiche un message clair et se termine avec le code de retour 1.

## Réponses aux questions

### Question 8 - `chiffre_par_jour.csv` dans un tableur

Le fichier utilise le point-virgule comme séparateur, comme `ventes.csv`. Dans un tableur réglé
en français, les deux colonnes (`jour` et `chiffre_affaires`) sont correctement séparées : dans ce
réglage régional, le point-virgule est le séparateur de listes.

Avec la virgule comme séparateur, sur une machine réglée en français, le tableur ne reconnaîtrait
pas la virgule comme séparateur de colonnes (en français, la virgule sert de séparateur décimal) :
chaque ligne se retrouverait entière dans la première colonne, et les valeurs décimales
risqueraient d'être mal interprétées. C'est pourquoi le point-virgule est le séparateur
habituel des fichiers CSV en français.

### Question 9 - Lancer le programme depuis le dossier `src`

Le programme affiche `Fichier des ventes introuvable : donnees/ventes.csv` et se termine avec le
code de retour 1. Les chemins `donnees/ventes.csv` et `sorties` sont **relatifs au dossier
courant**, c'est-à-dire au dossier depuis lequel on lance la commande, et non au dossier du
fichier Python. Depuis `src`, Python cherche `src/donnees/ventes.csv`, qui n'existe pas. Aucun
dossier `sorties` n'est créé dans `src`, car la lecture échoue avant l'écriture.

### Question 10 - Lancer le programme deux fois de suite

Non, `rapport.txt` ne contient pas les résultats en double : j'ai comparé l'empreinte du fichier
après le premier et le deuxième lancement, elle est identique (14 lignes dans les deux cas).

J'ai ouvert les fichiers avec le mode `"w"` (écriture), qui **efface le contenu précédent** à
chaque ouverture. Le mode `"a"` (ajout) aurait ajouté un second rapport à la suite du premier. Un
rapport décrit l'état des ventes au moment du calcul : il doit être remplacé, pas cumulé.
