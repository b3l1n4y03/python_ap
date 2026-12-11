"""14. Je maakt een variabele aan en noemt ze getal. Je kent er het getal 800 aan toe. Je gaat voor
dat getal na of het al dan niet deelbaar is door 3, al dan niet deelbaar door 5 en tenslotte al dan
niet tegelijk deelbaar door 3 en door 5. Je logt telkens het resultaat naar de console: "800 is (niet)
deelbaar door ..."""

getal = 800

if (getal % 3 == 0):
    print("Het is deelbaar door 3")

if (getal % 5 == 0):
    print("Het is deelbaar door 5")

if (getal % 3 == 0 and getal % 5 == 0):
    print("Het is deelbaar door 3 en door 5")