"""Oefening 1 
Schrijf een functie waaraan de lengtes van de twee rechthoekszijden van een rechthoekige driehoek moeten meegegeven worden. 
Geef als resultaat van de functie de lengte van de hypotenusa (dit is de schuine zijde) van de driehoek terug, berekend met de stelling van Pythagoras. 
Voeg binnen een main-functie een programma toe dat de lengtes van de kortere zijden van een rechthoekige driehoek aan de gebruiker vraagt, 
en de eerste functie gebruikt om de lengte van de hypotenusa te berekenen, en het resultaat weergeeft.
"""
import math

def bereken_hypotenusa(zijde1, zijde2):
    return math.sqrt(zijde1**2 + zijde2**2)

if __name__ == "__main__":
    rechthoekzijde1 = float(input("Hoe groot is de eerste rechthoekzijde van de driehoek? "))
    rechthoekzijde2 = float(input("Hoe groot is de tweede rechthoekzijde van de driehoek? "))
    
    hypotenusa = bereken_hypotenusa(rechthoekzijde1, rechthoekzijde2)
    resultaat = round(hypotenusa, 2)
    
    print(f"De lengte van de hypotenusa is: {resultaat}")
