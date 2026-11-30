# TP 10 - Compte de paiement mobile avec des classes

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Le compte du TP 8 est récrit avec des classes. Les modules `erreurs` et `saisie` sont repris du
TP 8 ; le dictionnaire et les fonctions du module `operations` sont remplacés par un objet
`Compte`.

## Organisation

```
src/tp10_compte/
    erreurs.py     exceptions (reprises du TP 8)
    saisie.py      saisir_montant (reprise du TP 8)
    formatage.py   formater_montant
    modeles.py     classes Operation et Compte
    main.py        menu
```

- `Operation` : nature (dépôt, retrait ou transfert), montant, frais, instant (reçu en paramètre) ;
  méthodes `__init__`, `__str__` et `__repr__`.
- `Compte` : titulaire, numéro de huit chiffres, solde (zéro à la création) et historique. Le
  solde et le numéro sont des **propriétés en lecture seule**. Le plafond et les taux de frais
  sont des **attributs de classe** (`PLAFOND`, `TAUX_FRAIS_RETRAIT`, `TAUX_FRAIS_TRANSFERT`).
  Méthodes : `deposer`, `retirer`, `transferer`, `__str__`, `__repr__`, `__eq__` (fondé sur le
  numéro) et la méthode statique `numero_est_valide`.
- J'ai ajouté `__hash__` (fondé lui aussi sur le numéro) : une classe qui définit `__eq__` sans
  `__hash__` devient non hachable, et le numéro ne change jamais.
- Le compte démarre à zéro : il faut commencer par un dépôt.

## Lancer le programme

```bash
uv sync
uv run compte
```

## Réponses aux questions

### Question 5 - Pourquoi la propriété `historique` renvoie-t-elle une copie ?

Si la propriété renvoyait la liste `_historique` elle-même, n'importe quel code extérieur pourrait
la modifier (`compte.historique.clear()`, `append`, etc.) et fausser l'historique sans passer par
les opérations. Avec une copie, l'appelant peut faire ce qu'il veut de sa liste : l'historique du
compte n'est pas touché. J'ai vérifié : après `h = compte.historique` puis `h.clear()`, `h` est
vide mais `compte.historique` contient toujours l'opération.

### Question 9 - Fonction `retirer(solde, montant)` ou méthode `retirer(self, montant)` ?

C'est la **fonction** du chapitre 8 qui peut laisser l'appelant oublier de mettre à jour le
solde. Elle renvoie le nouveau solde sans toucher au solde de l'appelant : si on écrit
`retirer(solde, 20000)` sans `solde = ...`, le retrait est calculé puis perdu, et le solde reste
à 100000 sans aucune erreur (je l'ai vérifié). La **méthode** modifie elle-même `self._solde` et
l'historique : l'état et les opérations sont réunis dans le même objet, et l'appelant n'a rien à
penser à mettre à jour.

### Question 10 - Modifier le solde depuis le mode interactif

- `compte.solde = 1000000` provoque une erreur :
  `AttributeError: property 'solde' of 'Compte' object has no setter`. La propriété n'a pas de
  méthode d'écriture, donc le solde ne peut pas être modifié par erreur. Il en va de même pour
  `compte.numero = ...`.
- `compte._solde = 1000000` **fonctionne** : aucune erreur, et `compte.solde` vaut maintenant
  1000000.

Conclusion : en Python, la protection des attributs repose sur une **convention**. Le tiret bas
initial signifie « attribut interne, n'y touchez pas », et la propriété en lecture seule protège
contre les erreurs ordinaires, mais Python n'empêche pas d'accéder à `_solde` : il fait confiance
au programmeur. Contrairement à `private` en C++, il n'y a pas d'interdiction réelle.

### Question 11 - `Compte` contient-elle un `print` ou un `input` ?

Non, et elle ne devrait pas. La classe s'occupe des règles du compte ; l'affichage et la saisie
sont dans `main.py`. Ainsi la même classe peut servir à un menu en terminal, à une interface
graphique ou à des tests, et les erreurs sont signalées par des exceptions que chaque programme
affiche à sa manière.
