"""
Oefening 7
Je maakt een functie is_integer() die nagaat of de karakters in een string een integer
vertegenwoordigen. Je verwijdert alle eventuele witruimte voor en na de ingevoerde
string. Je geeft True terug als de lengte na verwijderen van witruimte minstens 1
bedraagt en enkel uit getallen bestaat, of als het eerste karakter een + of een - is en
de rest allemaal getallen. Schrijf in een mai-functie een programma dat een string
vraagt aan de gebruiker en teruggeeft of het hier al dan niet om een integer gaat.
Zorg ervoor dat het programma niet loopt als deze oplossing wordt geïmporteerd
binnen een ander programma.
"""

def is_integer(text):
    text = text.strip()
    if len(text) == 1:
        return text.isdigit()
    if len(text) > 1:
        all_digits = True
        first_character_valid = text[0] in ["+", "-"] or text[0].isdigit()
        for character in text[1:]:
            all_digits = all_digits and character.isdigit()
            return first_character_valid and all_digits
    else:
        return False
    
if __name__ == "__main__":
    user_input = input("Geef iets dat uitziet als getal\n")
    if is_integer(user_input):
        print("Zier er uit als getal")
    else:
        print("Ziet er niet uit als getal")