'''''Oefening 7: brood
Beschrijf een klasse Brood (wit brood)
Zorg voor een method eet_sneetjes waarbij je een integer met het aantal te eten
sneetjes meegeeft
Wat krijg je terug van deze method? Een dictionary (dict) waarin je enkele
voedingsstatistieken (energie, eiwit, koolhydraten, suikers, vet) opslaat en
uitrekent voor het aantal sneetjes dat werd gegeten
Je vindt de nodige informatie
hier: https://www.brood.net/gezondheid/voedingswaarde/
Maak vervolgens 2 nieuwe klasses aan (via overerving): VolkorenBrood en
ZuurdesemBrood
Elke klasse gebruikt dezelfde eet_sneetjes method, maar met aangepaste
voedingsinformatie
'''

class Brood:
    def __init__(self):
        self.energie_per_snee = 74
        self.vet_per_snee = 1.6
        self.vet_verzadigd_per_snee = 0.1
        self.koolhydraten_per_snee = 14.3
        self.suiker_per_snee = 0.7
        self.vezels_per_snee = 0.8
        self.eiwitten_per_snee = 2.7
        self.zout_per_snee = 0.31

    def eet_sneetjes(self, aantal):
        return {
            "Energie" : round(self.energie_per_snee * aantal),
            "Vet" : round(self.vet_per_snee * aantal),
            "Vet Verzadigd" : round(self.vet_verzadigd_per_snee * aantal),
            "Koolhydraten" : round(self.koolhydraten_per_snee * aantal),
            "Suiker" : round(self.suiker_per_snee * aantal), 
            "Vezels" : round(self.vezels_per_snee * aantal), 
            "Eiwitten" : round(self.eiwitten_per_snee * aantal), 
            "Zout" : round(self.zout_per_snee * aantal)
        }
    
class VolkorenBrood(Brood):
    def __init__(self):
        self.energie_per_snee = 82
        self.vet_per_snee = 0.7
        self.vet_verzadigd_per_snee = 0.1
        self.koolhydraten_per_snee = 13.8
        self.suiker_per_snee = 0.7
        self.vezels_per_snee = 2.3
        self.eiwitten_per_snee = 3.8
        self.zout_per_snee = 0.34

class ZuurdesemBrood(Brood):
    def __init__(self):
        self.energie_per_snee = 83
        self.vet_per_snee = 0.6
        self.vet_verzadigd_per_snee = 0.1
        self.koolhydraten_per_snee = 15.0
        self.suiker_per_snee = 0.7
        self.vezels_per_snee = 1.8
        self.eiwitten_per_snee = 3.4
        self.zout_per_snee = 0.36

if __name__ == "__main__":
    wit = Brood()
    print("Wit brood:", wit.eet_sneetjes(3))
    volkoren = VolkorenBrood()
    print("Volkoren brood:", volkoren.eet_sneetjes(3))
    zuurdesem = ZuurdesemBrood()
    print("Zuurdesem brood:", zuurdesem.eet_sneetjes(3))