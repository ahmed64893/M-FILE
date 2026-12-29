class Article:
    def __init__(self, nom: str, prix: float, quantite: int = 0):
        if prix < 0 or quantite < 0:
            raise ValueError("Le prix et la quantité doivent être positifs.")
        self.nom = nom
        self.prix = float(prix)
        self.quantite = int(quantite)

    def ajouter_stock(self, qte: int) -> None:
        if qte <= 0:
            raise ValueError("La quantité ajoutée doit être positive.")
        self.quantite += qte

    def retirer_stock(self, qte: int) -> None:
        if qte <= 0 or qte > self.quantite:
            raise ValueError("Quantité invalide ou stock insuffisant.")
        self.quantite -= qte

    def valeur_stock(self) -> float:
        return self.prix * self.quantite


class Inventaire:
    def __init__(self):
        self.articles: dict[str, Article] = {}

    def ajouter_article(self, article: Article) -> None:
        self.articles[article.nom] = article

    def valeur_totale(self) -> float:
        return sum(a.valeur_stock() for a in self.articles.values())