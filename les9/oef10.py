'''''Oefening 10: De dierentuin 2.0 - dierentuinen
We blijven bij de dieren in de dierentuin en passen nu Dierentuin aan
- Pas dieren_per_kleur aan zodat het verschillende kleuren tegelijk als argument
kan nemen
- Dieren die voldoen aan één van de kleuren worden teruggegeven.
- Zorg voor twee instances van de Dierentuin klasse die elk een afzonderlijke
dierentuin vertegenwoordigen
- Zorg voor een manier om dieren te transfereren van de ene dierentuin naar de
andere. Implementeer hiervoor een verhuis_dier method met als attributen
ontvangende_dierentuin en een subklasse van Dier als argumenten
- Het eerste dier van het meegegeven type wordt verwijderd uit de dierentuin
waarop we de method hebben aangeroepen en toegevoegd aan de eerste kooi
van de ontvangende dierentuin
-Combineer de dieren_met_kleur en dieren_met_aantal_poten methods tot een
enkele method geef_dieren. Maak gebruik van keyword argumenten (kleur,
poten) zodat de method zelf kan uitmaken welke query moet gemaakt worden'''

class Dier:
    def __init__(self, kleur):
        self.soort = self.__class__.__name__
        self.kleur = kleur
        self.ruimte_nodig = 1
    
    def __str__(self):
        return f"{self.soort} met kleur {self.kleur}, {self.aantal_poten} poten"


class NulpotigDier(Dier):
    aantal_poten = 0
    ruimte_nodig = 1
    
    def __init__(self, kleur):
        super().__init__(kleur)


class TweepotigDier(Dier):
    aantal_poten = 2
    ruimte_nodig = 2
    
    def __init__(self, kleur):
        super().__init__(kleur)


class VierpotigDier(Dier):
    aantal_poten = 4
    ruimte_nodig = 3
    
    def __init__(self, kleur):
        super().__init__(kleur)


class Wolf(VierpotigDier):
    def __str__(self):
        return f"Au — {super().__str__()}"


class Schaap(VierpotigDier):
    def __init__(self, kleur):
        super().__init__(kleur)
    
    def __str__(self):
        return f"Baa — {super().__str__()}"


class Slang(NulpotigDier):
    def __init__(self, kleur):
        super().__init__(kleur)
    
    def __str__(self):
        return f"Sss — {super().__str__()}"


class Papegaai(TweepotigDier):
    def __init__(self, kleur):
        super().__init__(kleur)
    
    def __str__(self):
        return f"Krak — {super().__str__()}"


COMPATIBILITEIT = {
    Wolf: [Wolf, Schaap],
    Schaap: [Wolf, Schaap],
    Slang: [Slang],
    Papegaai: [Papegaai, Slang]
}

class Kooi:
    def __init__(self, identificatienummer):
        self.dieren = []
        self.identificatienummer = identificatienummer
        self.ruimte_beschikbaar = 5
    
    def voeg_dier_toe(self, dier):
        if self.dieren:
            laatste_dier = self.dieren[-1]
            if type(dier).__name__ not in [type(x).__name__ for x in COMPATIBILITEIT[type(laatste_dier)]]:
                print(f"{dier.soort} niet compatibel met {laatste_dier.soort}")
                return False
        
        totale_ruimte_nodig = sum((d.ruimte_nodig for d in self.dieren)) + dier.ruimte_nodig
        if totale_ruimte_nodig > self.ruimte_beschikbaar:
            print(f"Geen ruimte meer in kooi {self.identificatienummer}")
            return False
        
        self.dieren.append(dier)
        print(f"{dier.soort} toegevoegd aan kooi {self.identificatienummer}")
        return True
    
    def verhuis_dier(self):
        return True
    
    def __str__(self):
        if not self.dieren:
            return f"Kooi {self.identificatienummer}: Geen dieren"
        voorstelling = "\n  ".join(str(dier) for dier in self.dieren)
        totale_ruimte = sum(d.ruimte_nodig for d in self.dieren)
        return f"Kooi {self.identificatienummer} ({totale_ruimte}/{self.ruimte_beschikbaar} ruimte):\n  {voorstelling}"


class GroteKooi(Kooi):
    def __init__(self, identificatienummer):
        super().__init__(identificatienummer)
        self.ruimte_beschikbaar = 15


if __name__ == "__main__":
    wolf = Wolf("grijs")
    schaap1 = Schaap("wit")
    schaap2 = Schaap("zwart")
    slang = Slang("groen")
    papegaai = Papegaai("rood")

    print("Kleine Kooi test")
    kooi1 = Kooi(101)
    kooi1.voeg_dier_toe(wolf)
    kooi1.voeg_dier_toe(schaap1)
    kooi1.voeg_dier_toe(slang)
    kooi1.voeg_dier_toe(schaap2)
    print(kooi1)

    print("\nGrote Kooi test")
    grote_kooi = GroteKooi(102)
    grote_kooi.voeg_dier_toe(slang)
    grote_kooi.voeg_dier_toe(papegaai)
    print(grote_kooi)

