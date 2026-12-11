"""Oefening 5
Als we een lijst met elementen in een tekst weergeven scheiden we de elementen
doorgaans met een komma. Voor het laatste element komt dan een “en”.
Voorbeelden:
rozen
rozen en kranten
rozen, kranten en ketels
rozen, kranten, ketels en wanten
Schrijf een functie die een list van strings als enige parameter aanneemt. Jouw
functie geeft een string terug die alle alle elementen van de list geformatteerd
teruggeeft op de manier die je hierboven ziet. Je test de functie in je programma uit
met lists van verschillende lengtes."""

def format_lijst_elementen(lijst):
    if not lijst:
        return ""
    if len(lijst) == 1:
        return lijst[0]
    if len(lijst) == 2:
        return lijst[0] + " en " + lijst[1]
    return ", ".join(lijst[:-1]) + " en " + lijst[-1]

def lijst_elementen():
    lijst = []
    while True:
        woorden = input("Geef mij paar woorden: \n")
        if woorden == "":
            break
        lijst.append(woorden)
    print("De geformatteerde lijst is:")
    print(format_lijst_elementen(lijst))

if __name__ == "__main__":
    lijst_elementen()
