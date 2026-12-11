"""""Oefening 7
Een sublist is een list die deel is van een grotere list. Een sublist kan een list zijn die
bestaat uit een enkel element, meerdere element of zelfs geen enkel element.
Bijvoorbeeld: [1], [2], [3] en [4] zijn allen sublists van de list [1, 2, 3, 4]. De list [2, 3] is
eveneens een sublist van [1, 2, 3, 4], maar [2, 4] is geen sublist van [1, 2, 3, 4]
omdat elementen 2 en 4 niet aangrenzend zijn. Een lege list is een sublist van elke
list. Dus [] is een sublist van [1, 2, 3, 4]. Een list is ook een sublist van zichzelf, dus
[1, 2, 3, 4] is ook een sublist van [1, 2, 3, 4].
Schrijf een functie is_sublist die twee lists (een kleinere en een grotere) als
parameters aanneemt en bepaalt of de ene list een sublist is van de andere. De
functie geeft True terug als de kleinere list een sublist is van de grotere. In je
programma demonstreer je de werking van de functie."""

def is_sublist(short, long):
    for i in range(len(long)):
        if long [i:i+len(short)] == short:
            return True
        return False

print(is_sublist([1,2,3], [4,7,2,4,2,3,9,8]))
print(is_sublist([], [4,7,2,4,2,3,9,8]))
print(is_sublist([], []))
print(is_sublist([1,2,3], [1,2,3]))