import unittest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

class TestCsvReader(unittest.TestCase):

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("inexistant.csv")

    def test_prix_non_numerique(self):
        with open("test_prix_texte.csv", "w", encoding="utf-8") as f:
            f.write("1;Article;abc")

        with self.assertRaises(LigneInvalideException):
            charger_csv("test_prix_texte.csv")

    def test_prix_negatif(self):
        with open("test_prix_negatif.csv", "w", encoding="utf-8") as f:
            f.write("1;Article;-10")

        with self.assertRaises(PrixNegatifException):
            charger_csv("test_prix_negatif.csv")

    def test_csv_valide(self):
        with open("test_valide.csv", "w", encoding="utf-8") as f:
            f.write("1;Article1;10\n2;Article2;20\n3;Article3;30")

        articles = charger_csv("test_valide.csv")
        self.assertEqual(len(articles), 3)


if __name__ == "__main__":
    unittest.main()
    