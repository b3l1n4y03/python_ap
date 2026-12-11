"""
Oefening 5 
Schrijf een functie waaraan een string en de beschikbare ruimte in karakters als parameters kunnen worden meegegeven. 
De functie geeft een string terug waarbij voor de oorspronkelijke string spaties zijn toegevoegd zodat de string gezien de beschikbare ruimte 
in het midden zal komen te staan. Als de lengte van de string groter is dan de beschikbare ruimte dan dient gewoon de string te worden teruggegeven. 
Is de lengte van de string kleiner dan de beschikbare ruimte dan worden voor de oorspronkelijke string (len(string) - karakters) // 2 karakters 
witruimte toegevoegd. 
Schrijf een programma dat de functie een aantal keer demonstreert.

trukje: [1,2] * 5 of 'abc' * 5"""

def centreer(text, desired_length, filler_character="#"):
    if len(text) >= desired_length:
        return text
    else: 
        required_padding = desired_length - len(text)
        padding_left = required_padding // 2
        padding_right = required_padding - padding_left
        return (
            (filler_character * padding_left)
            + text
            +(filler_character * padding_right)
        )
    
if __name__ == "__main__":
    text = input("Wat wil je graag zeggen?\n")
    desired_length = int(input("Hoe lang moet ik het maken?\n"))
    print(centreer(text, desired_length))