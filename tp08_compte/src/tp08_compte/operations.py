"""Opérations sur le solde d'un compte (sans saisie ni affichage)."""

from tp08_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)

PLAFOND = 2_000_000
TAUX_FRAIS = 0.01
LONGUEUR_NUMERO = 8


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


def _verifier_montant(montant: int) -> None:
    """Lève MontantInvalideError si le montant n'est pas strictement positif."""
    if montant <= 0:
        raise MontantInvalideError(
            f"Le montant doit être strictement positif (reçu : {montant})."
        )


def _debiter(solde: int, montant: int) -> int:
    """Renvoie le solde après un débit de montant, frais de 1 % compris.

    Lève MontantInvalideError si le montant est négatif ou nul.
    Lève SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
    """
    _verifier_montant(montant)
    frais = round(montant * TAUX_FRAIS)
    necessaire = montant + frais
    if necessaire > solde:
        raise SoldeInsuffisantError(
            f"Solde insuffisant : {formater_montant(solde)} disponibles, "
            f"{formater_montant(necessaire)} nécessaires "
            f"(frais de {formater_montant(frais)} compris)."
        )
    return solde - necessaire


def deposer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un dépôt.

    Lève MontantInvalideError si le montant est négatif ou nul.
    Lève PlafondDepasseError si le nouveau solde dépasserait le plafond.
    """
    _verifier_montant(montant)
    nouveau_solde = solde + montant
    if nouveau_solde > PLAFOND:
        raise PlafondDepasseError(
            f"Plafond de {formater_montant(PLAFOND)} dépassé : "
            f"le solde serait de {formater_montant(nouveau_solde)}."
        )
    return nouveau_solde


def retirer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un retrait, frais de 1 % compris.

    Lève MontantInvalideError si le montant est négatif ou nul.
    Lève SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
    """
    return _debiter(solde, montant)


def transferer(solde: int, montant: int, numero: str) -> int:
    """Renvoie le nouveau solde après un transfert, frais de 1 % compris.

    Lève NumeroInvalideError si le numéro du destinataire n'a pas huit chiffres.
    Lève MontantInvalideError si le montant est négatif ou nul.
    Lève SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
    """
    if not (numero.isascii() and numero.isdigit() and len(numero) == LONGUEUR_NUMERO):
        raise NumeroInvalideError(
            f"Numéro invalide « {numero} » : il faut {LONGUEUR_NUMERO} chiffres."
        )
    return _debiter(solde, montant)
