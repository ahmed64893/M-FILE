from dataclasses import dataclass


@dataclass
class Contact:
    nom: str
    telephone: str
    email: str


class CarnetAdresses:
    def __init__(self):
        self.contacts: list[Contact] = []

    def ajouter(self, contact: Contact) -> None:
        self.contacts.append(contact)

    def rechercher(self, terme: str) -> list[Contact]:
        t = terme.lower()
        return [c for c in self.contacts if t in c.nom.lower() or t in c.email.lower()]

    def supprimer(self, nom: str) -> bool:
        avant = len(self.contacts)
        self.contacts = [c for c in self.contacts if c.nom.lower() != nom.lower()]
        return len(self.contacts) < avant