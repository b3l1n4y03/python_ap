"""Oefening 1
Schrijf een programma dat gehele getallen van de gebruiker leest en opslaat in een
list. Je programma gaat door met het lezen van waarden totdat de gebruiker 0
invoert. Dan zou het alle waarden moeten weergeven die door de gebruiker zijn
ingevoerd (behalve de 0) in oplopende volgorde, met één waarde op elke regel.
Gebruik ofwel de sort method of de sorted-functie om de list te ordenen."""
    
def getallen():
    lijst = []
    while True:
        getal = float(input("Welke getal wil je toevoegen? (0 om te stoppen)\n"))
        if getal == 0:
            break
        lijst.append(getal)
    gesorteerde_lijst = sorted(lijst)
    print("De getallen in oplopende volgorde:")
    for nummer in gesorteerde_lijst:
        print(nummer)

if __name__ == "__main__":
    getallen()
