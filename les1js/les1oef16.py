"""16. De FizzBuzz challenge! Je gebruikt de while-loop om alle getallen van 1 tot en met 100 te
loggen naar de console. Maar: wanneer een getal deelbaar is door 3 dan log je het woord Fizz
naar de console. Wanneer een getal deelbaar is door 5 dan log je het woord Buzz naar de
console. Tenslotte: wanneer het getal deelbaar is door 3 Ã©n door 5, dan log je het woord
FizzBuzz naar de console. Bvb: 1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13,
14, "Fizzbuzz", 16..."""

teller = 1

while teller <= 100:
    if teller % 3 == 0 and teller % 5 == 0:
        print("FizzBuzz")
    elif teller % 3 == 0:
        print("Fizz")
    elif teller % 5 == 0:
        print("Buzz")
    else:
        print(teller)
    teller += 1