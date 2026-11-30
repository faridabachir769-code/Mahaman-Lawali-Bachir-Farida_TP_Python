# TP 8 - Compte de paiement mobile avec exceptions

Programmation Python (Bachelor 3, semestre 5) - Université Islamique du Niger.

Un compte de paiement mobile qui ne s'arrête jamais sur une erreur de l'utilisateur : les
erreurs sont des exceptions, levées par les opérations et capturées par le menu.

## Organisation

```
src/tp08_compte/
    erreurs.py       CompteError et ses exceptions
    operations.py    deposer, retirer, transferer (ni input ni print)
    saisie.py        saisir_montant
    main.py          menu, historique
```

- `CompteError` est la classe mère de `MontantInvalideError`, `SoldeInsuffisantError`,
  `PlafondDepasseError` et de `NumeroInvalideError`, que j'ai ajoutée pour le numéro de
  destinataire qui n'a pas huit chiffres.
- Plafond du solde : 2 000 000 FCFA. Frais de 1 % sur les retraits et sur les transferts.
- Comme l'autorise l'énoncé, le solde est manipulé comme un entier dans `main` (le titulaire est
  une constante) au lieu d'être rangé dans un dictionnaire.
- Le solde initial est de 50 000 FCFA (constante `SOLDE_INITIAL`).

## Lancer le programme

```bash
uv sync
uv run compte
```

## Réponses aux questions

### Question 8 - Qui lève l'exception, qui la capture ?

| Essai | Fonction qui lève l'exception | Exception | Fonction qui la capture |
| --- | --- | --- | --- |
| Montant en lettres (`cent`) | `int()`, appelée dans `saisir_montant` | `ValueError` | `saisir_montant` elle-même (elle affiche un message et redemande) ; `main` n'en entend pas parler |
| Montant négatif (`-50`) | `deposer` (via `_verifier_montant`) | `MontantInvalideError` | `main` (`except CompteError`) |
| Retrait supérieur au solde | `retirer` (via `_debiter`) | `SoldeInsuffisantError` | `main` (`except CompteError`) |
| Numéro de sept chiffres | `transferer` | `NumeroInvalideError` | `main` (`except CompteError`) |
| Ctrl+C | `input()` (appelée dans `main` ou dans `saisir_montant`) | `KeyboardInterrupt` | `main` (`except KeyboardInterrupt`, autour de la boucle) |

Après Ctrl+C, le programme affiche un message, puis l'historique des opérations réussies, et se
termine proprement (code de retour 0), sans trace d'erreur.

### Question 9 - `except Exception` à la place de `except CompteError`

J'ai remplacé `except CompteError` par `except Exception` dans `main`, puis écrit `montan` au
lieu de `montant` dans `deposer`.

- **Avec `except Exception`**, l'utilisateur voit seulement : `Opération refusée : name 'montan'
  is not defined`, puis le menu revient. Le bogue est pris pour une erreur de l'utilisateur ; le
  programme continue comme si de rien n'était et aucun dépôt n'est enregistré.
- **Avant (avec `except CompteError`)**, le programme s'arrêtait avec une trace d'appels complète :
  `NameError: name 'montan' is not defined. Did you mean: 'montant'?`, avec le fichier et la ligne
  fautive.

Conclusion : il faut capturer les exceptions les plus précises possibles. `except CompteError`
attrape les erreurs prévues (celles de l'utilisateur) et laisse passer les vraies fautes de
programmation, qui doivent être vues et corrigées. `except Exception` les cache. J'ai remis
`except CompteError` après l'essai.
