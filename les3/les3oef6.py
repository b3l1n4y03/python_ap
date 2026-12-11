"""
Oefening 6
Maak een functie die een string als enige parameter heeft en een nieuwe string
teruggeeft die de oorspronkelijke correct van hoofdletters heeft voorzien. Je functie
maakt een hoofdletter van de eerste letter in de string (eventuele witruimte niet
meegerekend). Je gaat daarnaast van de eerste letter na een punt, uitroepteken of
vraagteken ook een hoofdletter maken. Schrijf een programma dat de functie een
aantal keer demonstreert.
"""
def corrigeer_hoofdletters(tekst, leestekens=(".", "!", "?")):
    resultaat = []
    vorig_teken = ' '  # Zorgt dat eerste letter een hoofdletter wordt

    for char in tekst:
        if vorig_teken in leestekens or vorig_teken == ' ' and char.isalpha():
            resultaat.append(char.upper())
        else:
            resultaat.append(char)
        vorig_teken = char

    return ''.join(resultaat)

if __name__ == "__main__":
    leestekens = (".", "!", "?")
    tekst = input("Geef een tekst in die je wilt corrigeren: ")
    gecorrigeerd = corrigeer_hoofdletters(tekst, leestekens)
    print(f"Gecorrigeerde tekst:\n{gecorrigeerd}")

