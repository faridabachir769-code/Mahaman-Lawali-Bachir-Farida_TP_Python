"""Exceptions propres au compte de paiement mobile."""


class CompteError(Exception):
    """Erreur de base : toutes les erreurs du compte en dérivent."""


class MontantInvalideError(CompteError):
    """Le montant est négatif ou nul."""


class SoldeInsuffisantError(CompteError):
    """Le solde ne suffit pas pour effectuer l'opération."""


class PlafondDepasseError(CompteError):
    """Le nouveau solde dépasserait le plafond autorisé."""


class NumeroInvalideError(CompteError):
    """Le numéro du destinataire n'est pas formé de huit chiffres."""
