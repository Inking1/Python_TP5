import os
import logging

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)



class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass



def charger_csv(chemin):
    if not os.path.exists(chemin):
        logging.error("Fichier introuvable")
        raise FichierIntrouvableException("Fichier CSV introuvable.")

    articles = []

    with open(chemin, encoding="utf-8") as fichier:
        for numero, ligne in enumerate(fichier, start=1):
            ligne = ligne.strip()

            if not ligne:
                continue

            colonnes = ligne.split(";")
            if len(colonnes) != 3:
                logging.error(f"Ligne {numero} invalide : mauvais nombre de colonnes")
                raise LigneInvalideException(f"Ligne {numero} invalide.")

            identifiant, nom, prix_brut = colonnes

            try:
                prix = float(prix_brut)
            except ValueError:
                logging.error(f"Ligne {numero} : prix non numérique")
                raise LigneInvalideException(f"Ligne {numero} : prix non numérique.")

            if prix <= 0:
                logging.error(f"Ligne {numero} : prix négatif")
                raise PrixNegatifException(f"Ligne {numero} : prix négatif.")

            articles.append({
                "id": identifiant,
                "nom": nom,
                "prix": prix
            })

    return articles
