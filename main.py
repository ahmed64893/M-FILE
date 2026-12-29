import os
from mysql_dao import BoutiqueMySQLDAO
from sqlite_dao import BoutiqueSQLiteDAO


def choisir_dao():
    print("Choisir la base : [1] SQLite (boutique.db)  [2] MySQL (boutique)")
    choix = input("> ").strip()
    if choix == "2":
        return BoutiqueMySQLDAO(
            host=os.getenv("MYSQL_HOST", "localhost"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DB", "boutique"),
        )
    return BoutiqueSQLiteDAO("boutique.db")


def menu() -> None:
    try:
        dao = choisir_dao()
    except RuntimeError as exc:
        print(f"Erreur de connexion : {exc}")
        return

    while True:
        print("\n--- Menu Boutique ---")
        print("1. Ajouter un produit")
        print("2. Lister les produits")
        print("3. Modifier le prix d'un produit")
        print("4. Ajouter un client")
        print("5. Lister les clients")
        print("6. Rechercher un client par email")
        print("0. Quitter")

        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                nom = input("Nom produit : ").strip()
                prix = float(input("Prix : ").strip())
                p = dao.ajouter_produit(nom, prix)
                print("Ajouté :", p)
            elif choix == "2":
                for p in dao.lister_produits():
                    print(p)
            elif choix == "3":
                pid = int(input("ID produit : ").strip())
                prix = float(input("Nouveau prix : ").strip())
                ok = dao.modifier_prix_produit(pid, prix)
                print("Mis à jour." if ok else "Produit introuvable.")
            elif choix == "4":
                nom = input("Nom client : ").strip()
                email = input("Email : ").strip()
                c = dao.ajouter_client(nom, email)
                print("Ajouté :", c)
            elif choix == "5":
                for c in dao.lister_clients():
                    print(c)
            elif choix == "6":
                email = input("Email à rechercher : ").strip()
                c = dao.rechercher_client_par_email(email)
                print(c if c else "Client introuvable.")
            elif choix == "0":
                break
            else:
                print("Option invalide.")
        except (ValueError, RuntimeError) as exc:
            print("Erreur :", exc)


if __name__ == "__main__":
    menu()