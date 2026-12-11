"""Oefening 3
Een bedrijf biedt verzending voor zijn artikelen tegen een tarief van 8,5 euro voor het eerste artikel in een bestelling
en 3 euro voor elk volgend artikel in dezelfde bestelling. Schrijf een functie die het aantal artikelen in de bestelling als enige parameter heeft.
Geef als resultaat de verzendkosten terug voor de bestelling. 
Voeg binnen een main-functie een programma toe dat het aantal artikelen leest dat door de gebruiker is gekocht en toon de verzendkosten."""

eerste_artikel_kost = 8.50
volgend_artikel_kost = 3

def artikelen(aantal):
    if aantal <= 0:
        return print("Geen antwoord")
    elif aantal == 1:
        return eerste_artikel_kost 
    else:
        return eerste_artikel_kost + (aantal_artikelen - 1) * volgend_artikel_kost

if __name__ == "__main__":
    aantal_artikelen = float(input("Hoeveel artikelen wil je sturen?\n"))
    resultaat = artikelen(aantal_artikelen)
    print(f"De kost zou €{resultaat}")