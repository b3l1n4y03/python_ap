"""Oefening 14
Eén van de oudste vormen van encryptie werd naar verluid gebruikt door Julius
Caesar. Hij wilde instructies sturen naar zijn generaals, zonder dat zijn vijanden de
boodschap zouden kunnen ontcijferen mocht ze in hun handen belanden. Hiervoor
werd het zgn Caesarcijfer ontwikkeld (https://nl.wikipedia.org/wiki/Caesarcijfer). Het
idee erachter is eenvoudig: elke letter in de originele boodschap wordt verschoven
met 3 plaatsen: A wordt D, B wordt E, C wordt F enz.
De drie laatste letters van het alfabet mappen terug op de beginletters. Niet-letter
karakters worden niet aangepast. Schrijf een programma die de encryptie uitvoert.
Laat de gebruiker toe de boodschap in te geven, alsook het getal dat dient te worden
opgeschoven (hierboven was dat 3). Zorg ervoor dat je programma zowel kleine als
grote letters encodeert. Je programma moet ook negatieve shifts ondersteunen,
zodat het programma ook kan gebruikt worden om de boodschap te ontcijferen.
Tip:
https://www.w3schools.com/python/ref_func_ord.asp
https://www.w3schools.com/python/ref_func_chr.asp
na de 26ste letter komt die terug naar de eerste letter...
"""

"""je kan hier letterwaarden bij weergeven
bv: nog steeds "letter as number" vragen
maar wel zeggen "letter 0 is letter a"
na verschuiving "letter 4 is letter e"
"""
message = input("Wat is jouw bericht? \n").strip(",.")
shifts = int(input("Hoe ver wil e verschuiven?\n"))
for letter in message:
    letter_as_number = ord(letter) - ord("a")
    if letter_as_number < 0 or letter_as_number >=26:
        print("Niet bruikbaar.")
    else:
        result = (letter_as_number + shifts) %26
        print(f"De letter na de shift is dus {chr(97 + result)}.")

