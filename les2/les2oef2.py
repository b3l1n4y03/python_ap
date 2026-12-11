"""""Oefening 2
Een mensenjaar, zo wordt gezegd, komt overeen met 7 hondenjaren. Honden
bereiken evenwel de volwassenheid in gemiddeld 2 jaar. Soms wordt gedacht dat
het beter is de eerste 2 mensenjaren als 10,5 hondenjaar te beschouwen en elk
volgend jaar als 4 hondenjaren. Schrijf een programma dat deze berekening maakt
voor een hond, van mensenjaren naar hondenjaren. Zorg dat het werkt voor honden
die jonger zijn dan drie en geef een bericht terug als de gebruiker een negatief getal
invoert.
"""
humanyears = int(input("Hoe oud is uw hond in mensenjaar?\n"))

if humanyears < 0:
    print("Dit kan niet kloppen")
elif humanyears <=2:
    print(f"Jouw hond is {(humanyears / 2) * 10.5} jaar oud")
else:   
    print(f"Jouw hond is {10.5 + (humanyears -2) * 4}")