from collections import deque
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import uuid


class ReservationException(Exception):
    """Exception de base pour les erreurs liées aux réservations."""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class CapaciteDepasseeException(ReservationException):
    """Levée lorsque le nombre de places dépasse la capacité disponible."""


class NombreInvalideException(ReservationException):
    """Levée lorsque le nombre de places demandé est invalide."""


class NomClientInvalideException(ReservationException):
    """Levée lorsque le nom du client est vide ou invalide."""


@dataclass
class Reservation:
    id_reservation: str
    nom_client: str
    nb_places: int
    horodatage: str


class Evenement:
    def __init__(self, nom: str, capacite: int, fichier_log: str = "reservations.log"):
        if not nom or not nom.strip():
            raise ValueError("Le nom de l'événement est requis.")
        if capacite <= 0:
            raise ValueError("La capacité doit être strictement positive.")

        self.nom = nom.strip()
        self.capacite = int(capacite)
        self.places_reservees = 0
        self.reservations: list[Reservation] = []
        self.file_attente: deque[tuple[str, int]] = deque()
        self.fichier_log = Path(fichier_log)

    def _logger(self, statut: str, detail: str) -> None:
        horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ligne = f"[{horodatage}] [{self.nom}] [{statut}] {detail}\n"
        with self.fichier_log.open("a", encoding="utf-8") as f:
            f.write(ligne)

    def reserver(self, nom_client: str, nb_places: int, ajouter_file_attente: bool = False) -> Reservation | None:
        nom_propre = (nom_client or "").strip()

        try:
            if not nom_propre:
                raise NomClientInvalideException("Nom du client requis.")
            if not isinstance(nb_places, int) or isinstance(nb_places, bool) or nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places
            reservation = Reservation(
                id_reservation=f"RES-{uuid.uuid4().hex[:8].upper()}",
                nom_client=nom_propre,
                nb_places=nb_places,
                horodatage=datetime.now().isoformat(timespec="seconds"),
            )
            self.reservations.append(reservation)
            self._logger(
                "OK",
                f"Réservation {reservation.id_reservation} confirmée pour {nom_propre} ({nb_places} places).",
            )
            print(
                f"Réservation confirmée pour {nom_propre} ({nb_places} places) "
                f"[ID: {reservation.id_reservation}]."
            )
            return reservation

        except ReservationException as exc:
            if isinstance(exc, CapaciteDepasseeException) and ajouter_file_attente:
                self.file_attente.append((nom_propre, nb_places))
                self._logger("ATTENTE", f"{nom_propre} ({nb_places} places) ajouté à la file d'attente.")
                print(f"Capacité atteinte : {nom_propre} placé en file d'attente.")
                return None

            self._logger("ERREUR", f"Tentative ({nom_propre or 'VIDE'}, {nb_places}) : {exc}")
            raise

    def afficher(self) -> None:
        print(
            f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées "
            f"(File d'attente: {len(self.file_attente)})"
        )


if __name__ == "__main__":
    event = Evenement("Concert", 5)

    try:
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    event.reserver("Sara", 3)
    try:
        event.reserver("Youssef", 4)
    except CapaciteDepasseeException as e:
        print("Erreur:", e)
        event.reserver("Youssef", 4, ajouter_file_attente=True)

    event.afficher()