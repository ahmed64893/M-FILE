from datetime import datetime
from pathlib import Path


class TransactionException(Exception):
    """Exception de base pour les erreurs liées aux transactions bancaires."""


class MontantNegatifException(TransactionException):
    """Levée lorsqu'un montant déposé ou retiré est négatif ou nul."""


class SoldeInsuffisantException(TransactionException):
    """Levée lorsqu'un retrait dépasse le solde disponible."""

    def __init__(self, message: str = "Solde insuffisant pour ce retrait."):
        super().__init__(message)


class CompteBancaire:
    def __init__(self, nom: str, solde: float = 0.0, journal_erreurs: str = "erreurs_banque.log"):
        if solde < 0:
            raise MontantNegatifException("Le solde initial ne peut pas être négatif.")
        self.nom = nom
        self.solde = float(solde)
        self.journal_erreurs = Path(journal_erreurs)

    def _logger_erreur(self, message: str) -> None:
        horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.journal_erreurs.open("a", encoding="utf-8") as fichier:
            fichier.write(f"[{horodatage}] [{self.nom}] {message}\n")

    def deposer(self, montant: float) -> None:
        try:
            if montant <= 0:
                raise MontantNegatifException("Le montant du dépôt doit être strictement positif.")
            self.solde += montant
        except TransactionException as exc:
            self._logger_erreur(f"Dépôt refusé : {exc}")
            raise

    def retirer(self, montant: float) -> None:
        try:
            if montant <= 0:
                raise MontantNegatifException("Le montant du retrait doit être strictement positif.")
            if montant > self.solde:
                raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
            self.solde -= montant
        except TransactionException as exc:
            self._logger_erreur(f"Retrait refusé : {exc}")
            raise

    def afficher(self) -> None:
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


if __name__ == "__main__":
    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()
        compte.retirer(150)
    except SoldeInsuffisantException as e:
        print("Erreur:", e)

    try:
        compte.deposer(-20)
    except MontantNegatifException as e:
        print("Erreur:", e)