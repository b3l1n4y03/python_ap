"""""Oefening 6
Om de hoofdprijs in een bepaalde loterij te winnen, moet men alle 6 nummers op
een loterijbriefje matchen met de 6 nummers tussen 1 en 49 die zijn getrokken door
de organisator van de loterij. Schrijf een programma dat een willekeurige selectie
van 6 nummers genereert voor een loterijbriefje. Zorg ervoor dat de 6 geselecteerde
nummers geen dubbele nummers bevatten.
Geef de nummers in oplopende volgorde weer.
"""
import random

def lotterij():
    lotterij = set()
    while len(lotterij) < 6:
        number = random.randint(1, 49)
        lotterij.add(number)
    sorted_lotterij = sorted(lotterij)
    print(f"Random getallen zijn {sorted_lotterij}")

lotterij()