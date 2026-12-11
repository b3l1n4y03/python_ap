"""""Oefening 4
Schrijf een programma die het aantal zijden van een veelhoek opvraagt. Geef dan
de naam van de veelhoek terug (bvb een zeshoek). Je programma ondersteunt
vormen van 3 tot en met 10 zijden. Als de gebruiker een waarde invoert die buiten
deze range valt dan reageer je met een gepaste melding.
Tip: Doe deze met match!"""

figuur = int(input("Hoeveel zijdens zijn er?\n"))

match figuur:
    case 3:
        print("Dit is een driehoek")
    case 4:
        print("Dit is een vierhoek")
    case 5:
        print("Dit is eenvijfhoek")        
    case 6:
        print("Dit is een zeshoek")        
    case 7:
        print("Dit is een zevenhoek")        
    case 8:
        print("Dit is een achthoek")        
    case 9:
        print("Dit is een negenhoek")
    case 10:
        print("Dit is een tienhoek")
    case _:
        print("Dit is geen waarde")