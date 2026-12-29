from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self) -> str:
        ts = f"[LOG] Action à {datetime.now()}"
        print(ts)
        return ts


class Validable(ABC):
    @abstractmethod
    def valider(self) -> None:
        """Valide l'état de l'objet."""


class Serializable:
    def to_json(self) -> str:
        donnees = {
            k: v for k, v in self.__dict__.items() if not k.startswith("_")
        }
        return json.dumps(donnees, ensure_ascii=False, indent=2)


class Historisable:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique: list[str] = []

    def enregistrer_action(self, action: str) -> None:
        self._historique.append(f"{datetime.now().isoformat(timespec='seconds')} - {action}")

    def historique(self) -> list[str]:
        return list(self._historique)


class Document(Horodatable, Historisable, Serializable, Validable):
    def __init__(self, titre: str, contenu: str):
        super().__init__()
        self.titre = titre
        self.contenu = contenu

    def valider(self) -> None:
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")

    def sauvegarder(self) -> None:
        self.horodatage()
        self.valider()
        self.enregistrer_action(f"Sauvegarde de '{self.titre}'")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print(doc.to_json())
    print("Historique:", doc.historique())