''''Oefening 9: De dierentuin 2.0 - kooien
Bestudeer de oefeningen uit het vorige labo mbt de dieren in de dierentuin
Er zijn momenteel geen beperkingen qua aantal dieren per kooi
Je beperkt het aantal dieren per kooi en maakt een GroteKooi klasse aan (zoals
bij de hoorntjes)
Je gebruikt hierbij hoeveel ruimte een dier nodig heeft en zorgt dat dat niet
groter (voor het totaal aantal dieren dat in de kooi zit) is dan een bepaalde kooi
ruimte biedt
Gebruik hiervoor een ruimte_nodig attribuut bij elk dier en een
ruimte_beschikbaar attribuut bij Kooi/GroteKooi
Definieer een dictionary waarin je beschrijft welke dieren bij welke andere dieren
mogen zitten. Keys: klasses en values: list van klasses die compatibel zijn met
dat bepaalde dier
Wanneer je een dier toevoegt aan een kooi check je voor compatibiliteit.
Wanneer dat niet het geval is, zorg je ervoor dat het dier niet wordt toegevoegd'''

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

    
    # COMPATIBILITEIT: dict [Any, list]= {
    #     Wolf: [Wolf, Schaap],
    #     Schaap: [Wolf, Schaap],
    #     Slang: [Slang],
    #     Papegaai: [Papegaai, Slang]
    # }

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
    wolf2 = Wolf("grijs")
    wolf3 = Wolf("grijs")
    schaap1 = Schaap("wit")
    schaap2 = Schaap("zwart")
    slang = Slang("groen")
    papegaai = Papegaai("rood")

    print("Kleine Kooi test")
    kooi1 = Kooi(101)
    kooi1.voeg_dier_toe(wolf)
    kooi1.voeg_dier_toe(wolf2)
    kooi1.voeg_dier_toe(wolf3)
    kooi1.voeg_dier_toe(schaap1)
    kooi1.voeg_dier_toe(slang)
    kooi1.voeg_dier_toe(schaap2)
    print(kooi1)

    print("\nGrote Kooi test")
    grote_kooi = GroteKooi(102)
    grote_kooi.voeg_dier_toe(slang)
    grote_kooi.voeg_dier_toe(papegaai)
    print(grote_kooi)

