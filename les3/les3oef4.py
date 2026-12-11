"""Oefening 4 
Schrijf een functie waaraan drie getallen als parameters meegegeven worden die als resultaat de mediaan (het midden) 
van die parameters teruggeeft. Voeg een programma toe dat drie waarden leest van de gebruiker en hun mediaan weergeeft. 
Hoe bereken je de mediaan of midden?  Met midden wordt het middelste element in de verdeling of de geordende verzameling bedoeld: 
bvb de mediaan van 4, 3 en 8 is 4.
Lees: een lijst met 3 getallen"""

def mediaan(waarde1, waarde2, waarde3):
    waardes = [waarde1, waarde2, waarde3]
    return sorted(waardes)[1]

if __name__ == "__main__":
    nummer1 = float(input("Geef mij de eerste waarde: "))
    nummer2 = float(input("Geef mij de tweede waarde: "))
    nummer3 = float(input("Geef mij de derde waarde: "))

    resultaat = mediaan(nummer1, nummer2, nummer3)
    print(f"De mediaan van de drie waarden is: {resultaat}")