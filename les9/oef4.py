'''''Oefening 4: transacties
Maak een klasse Transactie, waarbij elke object instance een storting of een
opname van een bankrekening vertegenwoordigt
Wanneer je een Transactie-instance creëert geef je een positief getal voor een
storting en een negatief getal voor een opname
Maak een klasse attribuut balans aan om de balans in de gaten te houden van
alle transacties
De balans zou op elk moment de som van stortingen en opnames moeten
bevatten'''

# class Transactie:
#     balans = 0

#     def __init__(self):
#         pass

#     def balans_zien(self):
#         print(f"U heeft op uw balans {Transactie.balans}")

#     def storten(self):
#         geld = float(input("Hoeveel wil je storten? "))
#         Transactie.balans += geld
#         print(f"U heeft +{geld} toegevoegd aan uw huidige {Transactie.balans} balans")

#     def opname(self):
#         geld = float(input("Hoeveel wil je opnemen? "))
#         Transactie.balans -= geld
#         print(f"U heeft -{geld} opgenomen aan uw huidige {Transactie.balans} balans")


# if __name__ == "__main__":
#     t = Transactie()
#     menu = float(input("Wat wil je graag storten(1), opnemen(2) of balans zien(3)? "))
#     match menu:
#         case 1:
#             t.storten()
#         case 2:
#             t.opname()
#         case 3:
#             t.balans_zien()


class Transactie:
    balans = 0

    def __init__(self, hoeveelheid):
        Transactie.balans += hoeveelheid
        self.hoeveelheid = hoeveelheid

    # @classmethod
    # def storten(cls, hoeveelheid):
    #     _ = Transactie(hoeveelheid)
    #     print(f"We hebben een nieuwe transactie en totale is {cls.balans}")

    # def bepaal_belasting(self):
    #     print(abs(self.hoeveelheid) * 0.1)

if __name__ == "__main__":
    t1 = Transactie(50)
    t2 = Transactie(30)
    t3 = Transactie(-10)
    print(f"Jouw totale balans is {Transactie.balans}")
    print(f"Waarde van individuele is {t1.hoeveelheid}")
    print(f"Waarde van individuele is {t2.hoeveelheid}")
    print(f"Waarde van individuele is {t3.hoeveelheid}") 
    