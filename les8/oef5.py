'''''Oefening 6: dierenkooien
We moeten onze dieren nog van kooien voorzien. Je werkt verder op de vorige
oefening en voorziet nu ook een klasse Kooi
Een kooi heeft een identificatienummer en je kan er zoveel dieren in stoppen als
nodig (denk aan de ijsbolletjes en de splat operator)
Maak een voeg_dieren_toe method aan waarmee je dierobjecten kunt
toevoegen (compositie)
Zorg ook voor een __str__ method

Oefening 7: dierentuin extended
We werken verder op de vorige oefening en voegen nu ook een Dierentuin
klasse toe. Deze klasse zal de volgende functionaliteiten ondersteunen:
Een voeg_kooien_toe method via dewelke je kooien kunt toevoegen aan de
dierentuin (compositie). Je gebruikt hiervoor een attribuut kooien (zoals in de
voorgaande oefeningen)
Een __str__ method via dewelke je de kooien kunt afdrukken en de dieren
die erin zitten
Een dieren_met_kleur method via dewelke je op basis van een kleurkeuze
alle dieren met een bepaalde kleur terugkrijgt
Een dieren_met_aantal_poten method via dewelke je op basis van een
aantal poten alle dieren met dit aantal poten terugkrijgt
Een totaal_aantal_poten method via dewelke je het totaal aantal poten van
alle dieren in je dierentuin terugkrijgt'''

class Dier:
    def __init__(self, kleur, aantal_poten):
        self.soort = self.__class__.__name__
        self.kleur = kleur
        self.aantal_poten = aantal_poten
    def __str__(self):
        return f"{self.soort} met kleur {self.kleur}, {self.aantal_poten} poten"

class Wolf(Dier):
    def __init__(self):
        super().__init__("grijs", 4)

class Schaap(Dier):
    def __init__(self, kleur):
        super().__init__(kleur, 4)

class Slang(Dier):
    def __init__(self, kleur):
        super().__init__(kleur, 0)

class Papegaai(Dier):
    def __init__(self, kleur):
        super().__init__(kleur, 2)

class Kooi:
    def __init__(self, identificatienummer):
        self.dieren = []
        self.identificatienummer = identificatienummer
    def voeg_dieren_toe(self, *dieren):
        for dier in dieren:
            self.dieren.append(dier)
    def __str__(self):
        voorstelling_dieren = "\n  ".join(str(dier) for dier in self.dieren)
        return f"Kooi {self.identificatienummer} bevat:\n  {voorstelling_dieren if voorstelling_dieren else 'Geen dieren'}"

if __name__ == "__main__":
    wolf1 = Wolf()
    schaap = Schaap("zwart")
    slang = Slang("rood")
    papegaai = Papegaai("groen")

    kooi1 = Kooi(101)
    kooi1.voeg_dieren_toe(wolf1, schaap)
    kooi2 = Kooi(102)
    kooi2.voeg_dieren_toe(slang, papegaai)

    print(str(kooi1))
    print(str(kooi2))

