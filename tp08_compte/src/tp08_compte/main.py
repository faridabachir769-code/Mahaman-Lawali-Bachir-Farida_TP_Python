"""Menu du compte de paiement mobile : le programme ne s'arrête jamais sur une erreur."""

from tp08_compte.erreurs import CompteError
from tp08_compte.operations import (
    deposer,
    formater_montant,
    retirer,
    transferer,
)
from tp08_compte.saisie import saisir_montant

TITULAIRE = "Farida"
SOLDE_INITIAL = 50_000


def afficher_menu() -> None:
    """Affiche les choix du menu."""
    print()
    print("1. Consulter le solde")
    print("2. Déposer")
    print("3. Retirer")
    print("4. Transférer")
    print("0. Quitter")


def afficher_historique(historique: list[str]) -> None:
    """Affiche les opérations réussies, dans l'ordre."""
    print()
    print("Historique des opérations réussies :")
    if not historique:
        print("  (aucune)")
    for ligne in historique:
        print(f"  - {ligne}")


def main() -> None:
    """Affiche le menu en boucle ; les erreurs du compte sont affichées sans quitter."""
    solde = SOLDE_INITIAL
    historique: list[str] = []
    print(f"Compte de {TITULAIRE} - solde initial : {formater_montant(solde)}")

    try:
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()
            try:
                match choix:
                    case "1":
                        print(f"Solde : {formater_montant(solde)}")
                    case "2":
                        montant = saisir_montant("Montant à déposer : ")
                        solde = deposer(solde, montant)
                        historique.append(f"Dépôt de {formater_montant(montant)}")
                        print(f"Dépôt effectué. Solde : {formater_montant(solde)}")
                    case "3":
                        montant = saisir_montant("Montant à retirer : ")
                        solde = retirer(solde, montant)
                        historique.append(f"Retrait de {formater_montant(montant)}")
                        print(f"Retrait effectué. Solde : {formater_montant(solde)}")
                    case "4":
                        numero = input("Numéro du destinataire : ").strip()
                        montant = saisir_montant("Montant à transférer : ")
                        solde = transferer(solde, montant, numero)
                        historique.append(
                            f"Transfert de {formater_montant(montant)} vers {numero}"
                        )
                        print(f"Transfert effectué. Solde : {formater_montant(solde)}")
                    case "0":
                        print("Fin du programme. Jazakoumoullahou Khayran !")
                        break
                    case _:
                        print("Choix invalide : tapez 1, 2, 3, 4 ou 0.")
            except CompteError as erreur:
                print(f"Opération refusée : {erreur}")
    except KeyboardInterrupt:
        print()
        print("Interruption (Ctrl+C) : fermeture du compte.")

    afficher_historique(historique)


if __name__ == "__main__":
    main()
