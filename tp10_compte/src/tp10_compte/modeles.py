"""Classes du domaine : Operation et Compte."""

from datetime import datetime

from tp10_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)
from tp10_compte.formatage import formater_montant

DEPOT = "dépôt"
RETRAIT = "retrait"
TRANSFERT = "transfert"
NATURES = (DEPOT, RETRAIT, TRANSFERT)


class Operation:
    """Une opération réussie sur un compte : nature, montant, frais et instant."""

    def __init__(
        self, nature: str, montant: int, frais: int, instant: datetime
    ) -> None:
        """Crée une opération ; l'instant est reçu en paramètre."""
        if nature not in NATURES:
            raise ValueError(f"Nature inconnue : {nature!r} (choix : {NATURES})")
        self.nature = nature
        self.montant = montant
        self.frais = frais
        self.instant = instant

    def __str__(self) -> str:
        """Renvoie une ligne lisible pour l'utilisateur."""
        texte = f"{self.instant:%d/%m/%Y %H:%M} - {self.nature} de "
        texte += formater_montant(self.montant)
        if self.frais > 0:
            texte += f" (frais : {formater_montant(self.frais)})"
        return texte

    def __repr__(self) -> str:
        """Renvoie une représentation destinée au programmeur."""
        return (
            f"Operation({self.nature!r}, {self.montant!r}, "
            f"{self.frais!r}, {self.instant!r})"
        )


class Compte:
    """Un compte de paiement mobile : titulaire, numéro, solde et historique."""

    PLAFOND = 2_000_000
    TAUX_FRAIS_RETRAIT = 0.01
    TAUX_FRAIS_TRANSFERT = 0.01
    LONGUEUR_NUMERO = 8

    def __init__(self, titulaire: str, numero: str) -> None:
        """Crée un compte à solde nul.

        Lève NumeroInvalideError si le numéro n'a pas huit chiffres.
        """
        if not Compte.numero_est_valide(numero):
            raise NumeroInvalideError(
                f"Numéro invalide « {numero} » : il faut {Compte.LONGUEUR_NUMERO} chiffres."
            )
        self.titulaire = titulaire
        self._numero = numero
        self._solde = 0
        self._historique: list[Operation] = []

    @property
    def numero(self) -> str:
        """Le numéro du compte (lecture seule)."""
        return self._numero

    @property
    def solde(self) -> int:
        """Le solde du compte (lecture seule) : il ne change que par les opérations."""
        return self._solde

    @property
    def historique(self) -> list[Operation]:
        """Renvoie une copie de la liste des opérations réussies."""
        return list(self._historique)

    @staticmethod
    def numero_est_valide(numero: str) -> bool:
        """Indique si le numéro est formé d'exactement huit chiffres."""
        return (
            numero.isascii()
            and numero.isdigit()
            and len(numero) == Compte.LONGUEUR_NUMERO
        )

    def deposer(self, montant: int, instant: datetime | None = None) -> Operation:
        """Dépose un montant sur le compte et renvoie l'opération créée.

        Lève MontantInvalideError si le montant est négatif ou nul.
        Lève PlafondDepasseError si le nouveau solde dépasserait le plafond.
        """
        self._verifier_montant(montant)
        nouveau_solde = self._solde + montant
        if nouveau_solde > Compte.PLAFOND:
            raise PlafondDepasseError(
                f"Plafond de {formater_montant(Compte.PLAFOND)} dépassé : "
                f"le solde serait de {formater_montant(nouveau_solde)}."
            )
        self._solde = nouveau_solde
        return self._enregistrer(DEPOT, montant, 0, instant)

    def retirer(self, montant: int, instant: datetime | None = None) -> Operation:
        """Retire un montant du compte, frais compris, et renvoie l'opération créée.

        Lève MontantInvalideError si le montant est négatif ou nul.
        Lève SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
        """
        return self._debiter(RETRAIT, montant, Compte.TAUX_FRAIS_RETRAIT, instant)

    def transferer(
        self, montant: int, numero: str, instant: datetime | None = None
    ) -> Operation:
        """Transfère un montant vers un autre numéro, frais compris.

        Lève NumeroInvalideError si le numéro du destinataire n'a pas huit chiffres.
        Lève MontantInvalideError si le montant est négatif ou nul.
        Lève SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
        """
        if not Compte.numero_est_valide(numero):
            raise NumeroInvalideError(
                f"Numéro invalide « {numero} » : il faut {Compte.LONGUEUR_NUMERO} chiffres."
            )
        return self._debiter(TRANSFERT, montant, Compte.TAUX_FRAIS_TRANSFERT, instant)

    def _verifier_montant(self, montant: int) -> None:
        """Lève MontantInvalideError si le montant n'est pas strictement positif."""
        if montant <= 0:
            raise MontantInvalideError(
                f"Le montant doit être strictement positif (reçu : {montant})."
            )

    def _debiter(
        self, nature: str, montant: int, taux: float, instant: datetime | None
    ) -> Operation:
        """Débite montant et frais du solde, puis enregistre l'opération."""
        self._verifier_montant(montant)
        frais = round(montant * taux)
        necessaire = montant + frais
        if necessaire > self._solde:
            raise SoldeInsuffisantError(
                f"Solde insuffisant : {formater_montant(self._solde)} disponibles, "
                f"{formater_montant(necessaire)} nécessaires "
                f"(frais de {formater_montant(frais)} compris)."
            )
        self._solde -= necessaire
        return self._enregistrer(nature, montant, frais, instant)

    def _enregistrer(
        self, nature: str, montant: int, frais: int, instant: datetime | None
    ) -> Operation:
        """Ajoute une opération à l'historique et la renvoie."""
        operation = Operation(nature, montant, frais, instant or datetime.now())
        self._historique.append(operation)
        return operation

    def __str__(self) -> str:
        """Renvoie une description lisible du compte."""
        return (
            f"Compte {self._numero} de {self.titulaire} - "
            f"solde : {formater_montant(self._solde)}"
        )

    def __repr__(self) -> str:
        """Renvoie une représentation destinée au programmeur."""
        return f"Compte({self.titulaire!r}, {self._numero!r})"

    def __eq__(self, autre: object) -> bool:
        """Deux comptes sont égaux s'ils ont le même numéro."""
        if not isinstance(autre, Compte):
            return NotImplemented
        return self._numero == autre._numero

    def __hash__(self) -> int:
        """Cohérent avec __eq__ : le hachage dépend du numéro, qui ne change jamais."""
        return hash(self._numero)
