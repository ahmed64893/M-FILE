from dataclasses import dataclass, field, replace, asdict
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float = field(compare=True)

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        if prix_reduit < 0:
            raise ValueError("Le prix réduit ne peut pas être négatif.")
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, data: str) -> "Livre":
        payload = json.loads(data)
        return cls(
            titre=payload["titre"],
            auteur=payload["auteur"],
            annee=int(payload["annee"]),
            prix=float(payload["prix"]),
        )

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Livre):
            return NotImplemented
        return self.prix < other.prix


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    livre_promo = livre.promo(7.50)
    print("Promo :", livre_promo.to_json())

    reconstitue = Livre.from_json(livre_promo.to_json())
    print("Reconstitué :", reconstitue == livre_promo)

    catalogue = sorted([
        livre,
        Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 6.50),
        Livre("Dune", "Frank Herbert", 1965, 14.90),
    ])
    print("Tri par prix :", [(l.titre, l.prix) for l in catalogue])