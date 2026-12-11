"""""Oefening 3
Je maakt een programma dat een letter van het alfabet vraagt aan de gebruiker. Als
de gebruiker een klinker (a, e, i, o of u) invoert dan volgt een bericht dat de letter die
is ingevoerd een klinker is. Bij invoer van y volgt de boodschap dat deze letter soms
als klinker, en soms als medeklinker kan gelden. In elk ander geval volgt de
boodschap dat een medeklinker werd ingevoerd. Bij een string die langer is dan 1
karakter zorg je voor een bericht dat je de uitkomst niet kan bereken als meer dan
één karakter werd ingevoerd. Tip: je kan dit laatste checken met de len() functie."""

letter = input("Welke letter denk je aan? ")
klinkers = "aeiou"

if len(letter) != 1:
    print("Dit is geen letter")
elif (letter in klinkers):
    print("Deze letter is een klinker")
elif (letter == "y"):
    print("Deze letter soms als klinker, en soms als medeklinker") 
else: 
    print("Deze letter is een medeklinker")