from datetime import datetime
import csv
import json
import xml.etree.ElementTree as ET


class Horodatable:
    """Mixin ajoutant un horodatage ISO."""

    def horodatage(self) -> str:
        return datetime.now().isoformat(timespec="seconds")


class Serializable:
    """Mixin pour sérialiser/désérialiser un objet en JSON, CSV et XML."""

    def _donnees_publiques(self) -> dict:
        return {
            k: v
            for k, v in self.__dict__.items()
            if not k.startswith("_") and k != "historique"
        }

    def to_json(self) -> str:
        return json.dumps(self._donnees_publiques(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str):
        return cls(**json.loads(json_str))

    def to_csv(self) -> str:
        donnees = self._donnees_publiques()
        from io import StringIO

        tampon = StringIO()
        writer = csv.DictWriter(tampon, fieldnames=list(donnees.keys()))
        writer.writeheader()
        writer.writerow(donnees)
        return tampon.getvalue().strip()

    def to_xml(self) -> str:
        racine = ET.Element(self.__class__.__name__)
        for cle, valeur in self._donnees_publiques().items():
            elem = ET.SubElement(racine, cle)
            elem.text = str(valeur)
        return ET.tostring(racine, encoding="unicode")


class Historisable:
    """Mixin conservant l'historique des états de l'objet."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.historique: list[tuple[datetime, dict]] = []

    def enregistrer_etat(self) -> None:
        etat = {
            k: v for k, v in self.__dict__.items() if k != "historique"
        }.copy()
        self.historique.append((datetime.now(), etat))


class Journalisable:
    """Mixin pour journaliser les actions."""

    def journaliser(self, message: str) -> None:
        ts = self.horodatage() if hasattr(self, "horodatage") else str(datetime.now())
        print(f"[Journal] {ts}: {message}")


class Contrat(Serializable, Historisable, Journalisable, Horodatable):
    def __init__(self, id: int, description: str):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc: str) -> None:
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


class Commande(Serializable, Historisable, Journalisable, Horodatable):
    def __init__(self, id: int, description: str):
        Historisable.__init__(self)
        self.id = id
        self.description = description


class Client(Serializable, Journalisable, Horodatable):
    def __init__(self, id: int, description: str):
        self.id = id
        self.description = description


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
    print("CSV:\n" + c.to_csv())
    print("XML:\n" + c.to_xml())