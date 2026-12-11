"""Oefening 12
Je maakt een computerprogramma dat het gemiddelde berekent van een reeks
waarden die door de gebruiker één voor één worden ingevoerd. Het programma blijft
naar nieuwe getallen vragen tot de gebruiker 0 ingeeft. Je toont een foutmelding als
het eerste getal dat de gebruiker ingeeft 0 zou zijn en het laatste getal 0 telt
uiteraard niet mee om het gemiddelde te berekenen.
"""
if __name__ == '__main__':
    total = 0
    user_input = int(input("Geef een getal. \n"))
    if user_input == 0:
        print("Geen geldige eerste waarde")
    else:
        iterations = 0
        while user_input != 0:
            total += user_input
            iterations += 1
            user_input = int(input("Geef een getal. \n"))
        print(f"Het gemiddelde is {total / iterations}")