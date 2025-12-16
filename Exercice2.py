import logging
from collections import deque

# Configuration du logger
logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================

class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# =========================


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.file_attente = deque()
        self.id_client = 1

    def reserver(self, nom_client, nb_places):
        if not nom_client.strip():
            logging.error("Nom client invalide")
            raise NomClientInvalideException("Nom du client requis.")

        if nb_places <= 0:
            logging.error("Nombre de places invalide")
            raise NombreInvalideException("Nombre de places invalide.")

        if self.places_reservees + nb_places > self.capacite:
            logging.warning(
                f"Capacité atteinte. Client {nom_client} ajouté à la file d'attente."
            )
            self.file_attente.append((self.id_client, nom_client, nb_places))
            self.id_client += 1
            raise CapaciteDepasseeException("Capacité dépassée. Client ajouté à la file d'attente.")

        client_id = self.id_client
        self.id_client += 1
        self.places_reservees += nb_places

        logging.info(
            f"Réservation réussie - ID:{client_id}, Client:{nom_client}, Places:{nb_places}"
        )

        print(f"Réservation confirmée (ID {client_id}) pour {nom_client} ({nb_places} places).")

    def afficher(self):
        print(
            f"Événement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} places réservées"
        )

    def afficher_file_attente(self):
        print("File d'attente :")
        for client in self.file_attente:
            print(f"ID {client[0]} - {client[1]} ({client[2]} places)")


# =========================


try:
    event = Evenement("Concert", 5)
    event.reserver("", 2)
except ReservationException as e:
    print("Erreur:", e)
