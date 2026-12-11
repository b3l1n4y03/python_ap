"""Oefening 9
Je maakt een functie genaamd volgend_priemgetal die een geheel getal als
parameter neemt en het eerste priemgetal dat groter is dan dat getal vindt en
teruggeeft. Voeg een programma toe dat een geheel getal leest van de gebruiker en
het eerste priemgetal teruggeeft dat groter is dan de ingevoerde waarde. Importeer
en gebruik je oplossing van de vorige oefening."""

def priemgetal(n):
    if n < 2:
        return False
    for potential_prime in range(2, n):
        if n % potential_prime == 0:
            return False
        return True

def volgende_priem(start):
    candidate = start + 1
    while True:
        if priemgetal(candidate):
            return candidate
        candidate =+1

if __name__ == "__main__":
    while True:
        user_input = (float(input("Geef mij een priemgetal\n")))
        print(volgende_priem(int(user_input)))