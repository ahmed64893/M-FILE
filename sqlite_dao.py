import sqlite3
from models import Client, Produit


class BoutiqueSQLiteDAO:
    def __init__(self, db_path: str = "boutique.db"):
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        try:
            with self._connect() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS produits (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        prix REAL NOT NULL CHECK (prix >= 0)
                    )
                    """
                )
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS clients (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE
                    )
                    """
                )
        except sqlite3.Error as exc:
            raise RuntimeError(f"Erreur d'initialisation SQLite : {exc}") from exc

    def ajouter_produit(self, nom: str, prix: float) -> Produit:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                    (nom, prix),
                )
                return Produit(id=cur.lastrowid, nom=nom, prix=float(prix))
        except sqlite3.Error as exc:
            raise RuntimeError(f"Ajout produit impossible : {exc}") from exc

    def lister_produits(self) -> list[Produit]:
        try:
            with self._connect() as conn:
                rows = conn.execute("SELECT id, nom, prix FROM produits ORDER BY id").fetchall()
                return [Produit(id=r["id"], nom=r["nom"], prix=r["prix"]) for r in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Lecture produits impossible : {exc}") from exc

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -> bool:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "UPDATE produits SET prix = ? WHERE id = ?",
                    (nouveau_prix, produit_id),
                )
                return cur.rowcount > 0
        except sqlite3.Error as exc:
            raise RuntimeError(f"Modification prix impossible : {exc}") from exc

    def ajouter_client(self, nom: str, email: str) -> Client:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "INSERT INTO clients (nom, email) VALUES (?, ?)",
                    (nom, email),
                )
                return Client(id=cur.lastrowid, nom=nom, email=email)
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Email déjà utilisé : {email}") from exc
        except sqlite3.Error as exc:
            raise RuntimeError(f"Ajout client impossible : {exc}") from exc

    def lister_clients(self) -> list[Client]:
        try:
            with self._connect() as conn:
                rows = conn.execute("SELECT id, nom, email FROM clients ORDER BY id").fetchall()
                return [Client(id=r["id"], nom=r["nom"], email=r["email"]) for r in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Lecture clients impossible : {exc}") from exc

    def rechercher_client_par_email(self, email: str) -> Client | None:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT id, nom, email FROM clients WHERE email = ?",
                    (email,),
                ).fetchone()
                if row is None:
                    return None
                return Client(id=row["id"], nom=row["nom"], email=row["email"])
        except sqlite3.Error as exc:
            raise RuntimeError(f"Recherche client impossible : {exc}") from exc