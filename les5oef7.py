"""""Oefening 7
Maak een programma dat alle door de gebruiker ingevoerde getallen bij elkaar
optelt. Het negeert daarbij alle invoer die niet uit een geldig getal bestaat (bvb een
woord). Je programma geeft de som weer nadat elk nummer is ingevoerd. Het geeft
een passend bericht weer telkens de gebruiker iets anders dan een getal heeft
ingevoerd. Verlaat het programma wanneer de gebruiker een lege regel invoert.
Zorg ervoor dat je programma correct werkt voor zowel integers als floats.
"""

import math

if __name__ == "__main__":
    totaal = []
    while True:
        getal = str(input("Geef mij een getal\n"))
        if getal == "":
            break 
        try:
            float_getal = float(getal)
            totaal.append(float_getal)
            som_totaal = sum(totaal)
            round_som_totaal = round(som_totaal)
            print(f"Huidige som: {round_som_totaal}")
        except ValueError:
            print("Ongeldige invoer, voer aub een geldig getal in.")