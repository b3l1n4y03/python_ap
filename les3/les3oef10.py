"""Oefening 10
Schrijf een functie die een willekeurig wachtwoord genereert. Het wachtwoord moet
een willekeurige lengte hebben tussen 7 en 10 tekens. Elk teken moet willekeurig
worden gekozen uit posities 33 tot 126 in de ASCII-tabel. Je functie heeft geen
parameters nodig. Het zal het willekeurig gegenereerde wachtwoord teruggeven als
resultaat. Voer de functie uit binnen je programma en zorg ervoor dat dat het alleen
wordt uitgevoerd als dit bestand niet in een ander bestand is geïmporteerd. Tip:
gebruik de random module en de chr-functie bij het oplossen van deze oefening.
"""
import random

def genereer_wachtwoord():
    lengte = random.randint(7, 10)
    wachtwoord = ''
    for index in range(lengte):
        symbool = random.randint(33, 126)
        wachtwoord += chr(symbool)
    return wachtwoord

if __name__ == "__main__":
    wachtwoord = genereer_wachtwoord()
    print(f"Het gegenereerde wachtwoord is: {wachtwoord}")
