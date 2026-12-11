'''Oefening 3: personen in een populatie
Maak een klasse Persoon aan
Voorzie ze van een klasse attribuut populatie die toeneemt elke keer je een
nieuwe persoon instantieert
Maak 5 personen aan en check dan of populatie op 5 staat
Gebruik de __del__ method om de populatie met eentje te laten afnemen
wanneer een instance van Persoon wordt verwijderd
Zoek op en test uit hoe je een object instance kunt verwijderen (als je object maakt, aantal bytes blijven nog over)
Zoek op en ga na wat garbage collection is in Python en hoe het
werkt: http://mng.bz/nP2a'''

class Persoon:
    population = 0

    def __init__(self):
        print(f"persoon {Persoon.population} wordt aangemaakt")
        Persoon.population += 1

    def __del__ (self):
        print(f"persoon {Persoon.population} wordt verwijdert")
        Persoon.population -= 1

if  __name__ == "__main__":
    personen = []
    for _ in range(5):
        personen.append(Persoon())
    print(f"er zijn nu {Persoon.population} personen, er worden verwijdert nu...")