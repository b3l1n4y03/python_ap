"""""Oefening 5
De lengte van een maand varieert van 28 tot 31 dagen. Je schrijft een programma
die de naam van een maand opvraagt als string. Je geeft een getal terug met het
aantal dagen. Voor februari geeft je “28 of 29 dagen” terug.
Tip: Doe deze een match!"""

maand = str(input("Geef de naam van een maand:\n"))

match maand:
    case "januari" | "maart" | "mei" | "juli" | "augustus" | "oktober" | "december":
        print("Deze maand is 31 dagen")
    case "april" | "juni" | "september" | "november":
        print("Deze maand is 30 dagen")
    case "februari":
        print("Deze maand is 28 of 29 dagen")
    case _:
        print("Ongeldige invoer, probeer opnieuw met een geldige maandnaam.")