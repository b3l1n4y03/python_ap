'''''Oefening 8: De dierentuin 2.0
Bestudeer de oefeningen uit het vorige labo mbt de dieren in de dierentuin
In plaats van elke dierenklasse rechtstreeks te laten erven van de klasse Dier,
maak je nieuwe klasses aan: NulpotigDier, TweepotigDier en VierpotigDier
Deze klasses erven van klasse Dier en bepalen het aantal poten van elke
instance
Pas nu klasses Wolf, Schaap, Slang en Papegaai zo aan dat elke klasse erft van
deze nieuwe klasses ipv rechtstreeks van Dier
Welke gevolgen zijn er voor je method beschrijvingen?
Werken we met een klasse attribuut: aantal_poten
Hebben we een __init__ method nodig in elke subklasse, of volstaat
Dier.__init__?
De __str__ method van elke klasse hoort behalve de string die we nu
teruggeven ook het dierengeluid dat elk dier maakt mee te geven. Dus bij
schaap: Baa — wit schaap, 4 poten
Hoe kan je overerving gebruiken om zoveel mogelijk code hergebruik te
hebben?'''

class Dier:
    def __init__(self, kleur):
        self.soort = self.__class__.__name__
        self.kleur = kleur

    def __str__(self):
        return f"{self.soort} met kleur {self.kleur}, {self.aantal_poten} poten"

class NulpotigDier(Dier):
    aantal_poten = 0
    
    def __init__(self, kleur):
        super().__init__(kleur)


class TweepotigDier(Dier):
    aantal_poten = 2
    
    def __init__(self, kleur):
        super().__init__(kleur)


class VierpotigDier(Dier):
    aantal_poten = 4
    
    def __init__(self, kleur):
        super().__init__(kleur)

class Wolf(VierpotigDier):
    def __str__(self):
        return f"Aauu — {super().__str__()}"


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
        return f"Piep — {super().__str__()}"

if __name__ == "__main__":
    wolf1 = Wolf("grijs")
    schaap1 = Schaap("zwart")
    slang1 = Slang("rood")
    papegaai1 = Papegaai("groen")

    print(wolf1)
    print(schaap1)
    print(slang1)
    print(papegaai1)