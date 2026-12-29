import copy
import datetime


class ValidationMixin:
    """Vérifie que le titre est renseigné et non vide."""

    def valider_titre(self, titre: str) -> str:
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire et ne peut pas être vide.")
        return titre.strip()


class HistoriqueMixin:
    """Enregistre les versions antérieures de la description."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique: list[tuple[datetime.datetime, str]] = []

    def enregistrer_version(self, description: str) -> None:
        copie_desc = copy.deepcopy(description)
        self._historique.append((datetime.datetime.now(), copie_desc))

    def afficher_historique(self) -> None:
        if not self._historique:
            print("Aucune version antérieure enregistrée.")
            return
        print(f"Historique des versions pour '{getattr(self, 'titre', 'Tâche')}':")
        for idx, (horodatage, desc) in enumerate(self._historique, start=1):
            print(f"  [{idx}] {horodatage.isoformat(timespec='seconds')} -> {desc}")


class JournalisationMixin:
    """Affiche dans la console une trace horodatée des actions."""

    def journaliser(self, action: str) -> None:
        maintenant = datetime.datetime.now().isoformat(timespec="seconds")
        print(f"[JOURNAL {maintenant}] {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Classe principale composée de mixins pour la gestion de tâches."""

    def __init__(self, titre: str, description: str):
        super().__init__()
        self.titre = self.valider_titre(titre)
        self.description = copy.deepcopy(description)
        self.date_creation = datetime.datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'.")

    def mettre_a_jour(self, description: str) -> None:
        self.titre = self.valider_titre(self.titre)
        self.enregistrer_version(self.description)
        self.description = copy.deepcopy(description)
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'.")


if __name__ == "__main__":
    tache = Tache("Rédiger le rapport", "Version initiale du rapport.")
    tache.mettre_a_jour("Ajout des graphiques et de la conclusion.")
    tache.mettre_a_jour("Relecture finale et correction orthographique.")
    tache.afficher_historique()