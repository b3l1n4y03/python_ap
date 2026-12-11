"""Oefening 3
Schrijf een programma dat woorden aan de gebruiker als input vraagt zolang de
gebruiker geen lege lijn teruggeeft. Nadat dit laatste gebeurd is geeft het programma
elk woord dat is ingevoerd exact één keer terug. De woorden moeten weergegeven
worden in dezelfde volgorde als ze werden ingevoerd. Bvb als de gebruiker
volgende woorden heeft ingegeven:

Python
Rust
Ruby
Python
JavaScript
Rust

Dan geeft het programma het volgende terug:
Python
Rust
Ruby
JavaScript
"""

def dictionary_lijst():
    lijst = {}
    while True:
        woorden = (str(input("Geef mij paar woorden: \n")))
        if woorden == "":
            break
        lijst[woorden] = lijst.get(woorden, 0) + 1
    print("De unieke woorden zijn:")
    for woord in lijst:
        print(woord)

if __name__ == "__main__":
    dictionary_lijst()
