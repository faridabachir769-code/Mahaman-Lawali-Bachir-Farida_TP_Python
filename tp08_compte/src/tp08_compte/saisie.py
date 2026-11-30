"""Saisies au clavier."""


def saisir_montant(message: str) -> int:
    """Demande un entier et redemande tant que la saisie n'en est pas un.

    Le signe n'est pas vérifié ici : c'est le rôle des opérations.
    """
    while True:
        texte = input(message)
        try:
            return int(texte)
        except ValueError:
            print("Saisie invalide : tapez un nombre entier, en chiffres.")
