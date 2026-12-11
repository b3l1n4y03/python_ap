from oef1 import Bolletje, maak_bolletjes

class Hoorntje:
    maximum_bolletjes = 3
    def __init__(self):
        self.bolletjes : list[Bolletje] = []
    def bolletjes_toevoegen(self, bolletje):
        if len(bolletje) < self.maximum_bolletjes:
            self.bolletjes.append(bolletje)

class Reuzehoorntje:
    maximum_bolletjes = 5
    def __init__(self):
        self.bolletjes : list[Bolletje] = []
    def bolletjes_toevoegen(self, bolletje):
        if len(bolletje) < self.maximum_bolletjes:
            self.bolletjes.apppend(bolletje)
    
def __str__(self):
    smaken = []
    for bolletje in self.bolletjes:
        smaken.append(bolletje.smaak)
    return f"een hoortnje met {','.join(smaken)}"

if __name__ == "__main__":
    hoorntje = Hoorntje()
    reuzen_hoorntje = Reuzehoorntje()
    hoorntje.bolletjes_toevoegen(Bolletje("chocolade"), Bolletje("pistache"))
    reuzen_hoorntje.bolletjes_toevoegen(Bolletje("mokka"), Bolletje("stracciatella"), Bolletje("banaan"), Bolletje("mandarijn"), Bolletje("kiwi"))
    print(reuzen_hoorntje)
    print(hoorntje)
