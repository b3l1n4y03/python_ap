'''''Oefening 5: enveloppen
Schrijf een klasse Envelop, met twee attributen: gewicht (een float, in gram) en
is_verstuurd (een boolean, met False als default)
Je maakt drie methods:
verstuur, die is_verstuurd op True zet. Maar enkel indien de envelop
voldoende gefrankeerd is
frankeer, die portokosten als argument heeft
portokosten_nodig, die meegeeft hoeveel portokosten de envelop nodig
heeft. Je zorgt ervoor dat dit automatisch resulteert in gewicht van de
enveloppe x 10. Deze method moet worden uitgevoerd voor de envelop kan
gefrankeerd worden. Maak hiervoor een instance variabele aan.
Schrijf een klasse GroteEnvelop die op dezelfde manier werkt als Envelop (!
overerving). Enkel is de portokost hier 15 x het gewicht
'''

class Envelop:
    def __init__(self, gewicht, verstuur = False):
        self.gewicht = gewicht
        self.is_verstuur = verstuur
        self.gefrankeerd = 0
        self.portokosten_nodig = gewicht * 10
        pass

    def frankeer (self, bedrag):
        self.gefrankeerd += bedrag
    
    def verstuur(self):
        if self.gefrankeerd >= self.portokosten_nodig:
            self.is_verstuurd = True
            print("De envelop is verstuurd.")
        else:
            print(f"Te weinig gefrankeerd: je hebt {self.gefrankeerd} maar hebt {self.portokosten_nodig} nodig.")

class GroteEnvelop(Envelop):
    def __init__(self, gewicht):
        super().__init__(gewicht)
        self.portokosten_nodig = self.gewicht * 15

if __name__ == "__main__":
    Envelop_print = Envelop(5)
    Grote_Envelop_print = GroteEnvelop(15)
    print(Envelop_print)
    print(Grote_Envelop_print)