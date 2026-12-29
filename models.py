from dataclasses import dataclass


@dataclass
class Produit:
    id: int | None
    nom: str
    prix: float

    def __str__(self) -> str:
        return f"[{self.id}] {self.nom} — {self.prix:.2f} €"


@dataclass
class Client:
    id: int | None
    nom: str
    email: str

    def __str__(self) -> str:
        return f"[{self.id}] {self.nom} <{self.email}>"