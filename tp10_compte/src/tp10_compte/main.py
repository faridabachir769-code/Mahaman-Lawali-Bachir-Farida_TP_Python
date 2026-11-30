"""Menu du compte de paiement mobile, avec un objet Compte."""

from tp10_compte.erreurs import CompteError
from tp10_compte.formatage import formater_montant
from tp10_compte.modeles import Compte
from tp10_compte.saisie import saisir_montant

TITULAIRE = "Farida"
NUMERO = "90123456"


def afficher_menu() -> None:
    """Affiche les choix du menu."""
    print()
    print("1. Consulter le solde")
    print("2. Déposer")
    print("3. Retirer")
    print("4. Transférer")
    print("0. Quitter")


def afficher_historique(compte: Compte) -> None:
    """Affiche les opérations réussies du compte, dans l'ordre."""
    print()
    print("Historique des opérations réussies :")
    if not compte.historique:
        print("  (aucune)")
    for operation in compte.historique:
        print(f"  - {operation}")


def main() -> None:
    """Affiche le menu en boucle ; les erreurs du compte sont affichées sans quitter."""
    compte = Compte(TITULAIRE, NUMERO)
    print(compte)

    try:
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()
            try:
                match choix:
                    case "1":
                        print(f"Solde : {formater_montant(compte.solde)}")
                    case "2":
                        compte.deposer(saisir_montant("Montant à déposer : "))
                        print(
                            f"Dépôt effectué. Solde : {formater_montant(compte.solde)}"
                        )
                    case "3":
                        compte.retirer(saisir_montant("Montant à retirer : "))
                        print(
                            f"Retrait effectué. Solde : {formater_montant(compte.solde)}"
                        )
                    case "4":
                        numero = input("Numéro du destinataire : ").strip()
                        compte.transferer(
                            saisir_montant("Montant à transférer : "), numero
                        )
                        print(
                            f"Transfert effectué. Solde : {formater_montant(compte.solde)}"
                        )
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

    afficher_historique(compte)


if __name__ == "__main__":
    main()
