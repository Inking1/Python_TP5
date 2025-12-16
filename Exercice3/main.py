from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    try:
        articles = charger_csv("articles.csv")
        for article in articles:
            print(article)
    except FichierIntrouvableException as e:
        print("Erreur fichier :", e)
    except LigneInvalideException as e:
        print("Erreur de format :", e)
    except PrixNegatifException as e:
        print("Erreur de prix :", e)
    except CsvException as e:
        print("Erreur CSV :", e)


if __name__ == "__main__":
    main()
