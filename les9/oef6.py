'''''Oefening 6: mobiele toestellen
Maak een klasse MobielToestel aan die een mobiel telefoontoestel
vertegenwoordigt
Zorg voor een kies_nummer method die een nummer voor je oproept. Als
resultaat wordt een gepaste string teruggegeven in hoofdletters.
Maak een subklasse SmartPhone die de method van de base klasse gebruikt
maar een eigen method open_app heeft
Maak een subklasse iPhone aan die zijn eigen open_app method heeft, maar
ook een eigen kies_nummer method die de kies_nummer method van de base
klasse oproept, maar een de string teruggeeft in lowercase'''

class MobielToestel:
    def kies_nummer(self, nummer):
        return f"Hallo, je belt het nummer {nummer}".upper()

class SmartPhone(MobielToestel):
    def open_app(self, app_naam):
        return f"Deze {app_naam} app werdt nu geopend"

class iPhone(SmartPhone):
    def kies_nummer(self, nummer):
        gekozen_nummer = super().kies_nummer(nummer)
        return gekozen_nummer.lower()
    
    def open_app(self, app_naam):
        return super().open_app(app_naam)
    
if __name__ == "__main__":
    mobiel = MobielToestel()
    print(f"De mobiele toestel: {mobiel.kies_nummer("0489660093")}")
    smartphone = SmartPhone()
    print(f"De smartphone toestel: {smartphone.open_app("Whatsapp")}")
    iphone = iPhone()
    print(f"De iPhone toestel: {iphone.kies_nummer("04897798312")}")
    print(f"De iPhone toestel: {iphone.open_app("Instagram")}")