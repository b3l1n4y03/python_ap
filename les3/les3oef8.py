"""
Oefening 8
Een priemgetal is een geheel getal groter dan één dat alleen deelbaar is door één
en zichzelf. Schrijf een functie die bepaalt of zijn parameter een priemgetal is, en
geef True terug als dat zo is, en anders False. Schrijf in een functie main een
programma dat een geheel getal van de gebruiker leest en een bericht weergeeft dat
aangeeft of het priemgetal is of niet. Zorg ervoor dat het hoofdprogramma niet wordt
uitgevoerd als het bestand met jouw oplossing wordt geïmporteerd in een ander
programma.
"""
def prime(getal):
    if getal < 2:
        return False
    for potential_divisor in range(2, getal):
        if getal % potential_divisor == 0:
            return False
        return True

if __name__ == "__main__":
    while True: 
        user_input = float(input("Geef een priem getal: \n"))
        print(prime(int(user_input)))
