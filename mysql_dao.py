from models import Client, Produit

try:
    import mysql.connector
    from mysql.connector import Error as MySQLError
except ImportError:  # pragma: no cover
    mysql = None
    MySQLError = Exception


class BoutiqueMySQLDAO:
    def __init__(
        self,
        host: str = "localhost",
        user: str = "root",
        password: str = "",
        database: str = "boutique",
        port: int = 3306,
    ):
        if mysql is None:
            raise RuntimeError("Installez 'mysql-connector-python' pour utiliser MySQL.")
        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
            "port": port,
        }
        self._init_db()

    def _connect(self):
        try:
            return mysql.connector.connect(**self.config)
        except MySQLError as exc:
            raise RuntimeError(f"Connexion MySQL impossible : {exc}") from exc

    def _init_db(self) -> None:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(120) NOT NULL,
                    prix DECIMAL(10, 2) NOT NULL CHECK (prix >= 0)
                )
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(120) NOT NULL,
                    email VARCHAR(180) NOT NULL UNIQUE
                )
                """
            )
            conn.commit()
        finally:
            conn.close()

    def ajouter_produit(self, nom: str, prix: float) -> Produit:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("INSERT INTO produits (nom, prix) VALUES (%s, %s)", (nom, prix))
            conn.commit()
            return Produit(id=cur.lastrowid, nom=nom, prix=float(prix))
        except MySQLError as exc:
            conn.rollback()
            raise RuntimeError(f"Ajout produit MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def lister_produits(self) -> list[Produit]:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, prix FROM produits ORDER BY id")
            return [Produit(id=r[0], nom=r[1], prix=float(r[2])) for r in cur.fetchall()]
        finally:
            conn.close()

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -> bool:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("UPDATE produits SET prix = %s WHERE id = %s", (nouveau_prix, produit_id))
            conn.commit()
            return cur.rowcount > 0
        except MySQLError as exc:
            conn.rollback()
            raise RuntimeError(f"Modification prix MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def ajouter_client(self, nom: str, email: str) -> Client:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("INSERT INTO clients (nom, email) VALUES (%s, %s)", (nom, email))
            conn.commit()
            return Client(id=cur.lastrowid, nom=nom, email=email)
        except MySQLError as exc:
            conn.rollback()
            if getattr(exc, "errno", None) == 1062:
                raise ValueError(f"Email déjà utilisé : {email}") from exc
            raise RuntimeError(f"Ajout client MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def lister_clients(self) -> list[Client]:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, email FROM clients ORDER BY id")
            return [Client(id=r[0], nom=r[1], email=r[2]) for r in cur.fetchall()]
        finally:
            conn.close()

    def rechercher_client_par_email(self, email: str) -> Client | None:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, email FROM clients WHERE email = %s", (email,))
            row = cur.fetchone()
            if row is None:
                return None
            return Client(id=row[0], nom=row[1], email=row[2])
        finally:
            conn.close()