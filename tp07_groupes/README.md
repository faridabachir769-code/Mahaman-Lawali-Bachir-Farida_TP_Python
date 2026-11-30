# TP 7 - Groupes du projet intégrateur et calendrier des jalons

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Projet empaqueté créé avec `uv init --package`. Il forme des groupes d'étudiants au hasard et
affiche le calendrier des jalons du projet intégrateur.

## Organisation

```
src/tp07_groupes/
    tirage.py       former_groupes, equilibrer
    calendrier.py   dates_des_jalons, jours_restants
    main.py         programme principal
```

La commande `groupes` est déclarée dans `pyproject.toml` (section `[project.scripts]`) :
`groupes = "tp07_groupes.main:main"`. Ruff est installé comme dépendance de développement
(`uv add --dev ruff`).

## Lancer le programme

```bash
uv sync
uv run groupes        # groupes de 3 (valeur par défaut)
uv run groupes 4      # groupes de 4
uv run ruff check .   # analyse du code
```

Le calendrier est calculé pour un lancement le lundi 14/12/2026 (constante `DATE_LANCEMENT`) ;
le nombre de jours restants est compté à partir de la date du jour.

## Réponses aux questions

### Question 8 - Les groupes changent-ils d'un lancement à l'autre ? Et avec `random.seed` ?

Sans graine, les groupes sont **différents à chaque lancement** : j'ai lancé le programme trois
fois et j'ai obtenu trois répartitions différentes, car `random.shuffle` part d'une valeur
imprévisible.

Après l'ajout de `random.seed(42)` au début de `main`, trois lancements successifs donnent
**exactement les mêmes groupes** : la graine fixe la suite de nombres pseudo-aléatoires.

- On voudrait **fixer la graine** pour tester le programme ou corriger un bogue (on obtient
  toujours le même résultat), pour des tests automatiques, ou pour qu'un tirage puisse être
  refait à l'identique et vérifié par quelqu'un d'autre.
- On ne doit **surtout pas** la fixer pour le vrai tirage des groupes : le résultat deviendrait
  prévisible, donc le tirage ne serait plus équitable (quelqu'un qui connaît la graine peut
  calculer les groupes à l'avance, ou en essayer plusieurs jusqu'à obtenir celui qui l'arrange).
  Il en va de même pour une loterie ou pour tout tirage où le hasard doit rester imprévisible.

### Question 9 - Pourquoi `jours_restants` reçoit-elle la date du jour en paramètre ?

Si la fonction appelait elle-même `date.today()`, son résultat dépendrait de l'horloge de la
machine : le même appel donnerait un résultat différent chaque jour, et on ne pourrait pas
vérifier le résultat par un test. En recevant la date du jour en paramètre, la fonction ne dépend
que de ses arguments : `jours_restants(date(2026, 12, 14), date(2026, 12, 1))` donne toujours 13.
La fonction est prévisible et testable, et c'est `main` qui décide quelle date utiliser.

### Question 10 - Que signale `uv run ruff check .` ?

Sur le code final, Ruff répond `All checks passed!` : il ne signale rien. Pour vérifier qu'il
fonctionne, j'ai ajouté temporairement un `import os` inutilisé dans `main.py` ; Ruff a signalé :

```
F401 [*] `os` imported but unused
 --> src/tp07_groupes/main.py:3:8
```

C'est un import qui n'est jamais utilisé. Je l'ai supprimé.
