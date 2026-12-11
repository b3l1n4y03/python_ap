"""""Oefening 8
Python gebruikt een hashtag om het begin van een commentaarregel aan te geven.
Deze regel bestaat vervolgens volledig uit commentaar. In deze oefening maak je
een programma dat alle opmerkingen uit een Python-bestand verwijdert. Controleer
elke regel in het bestand om te bepalen of een #-teken aanwezig is. Als dit het geval
is verwijdert het programma alle tekens van het #-teken tot het einde van de regel
(we negeren de situatie waarin het commentaarteken ergens in het midden van een
regel voorkomt). Sla het gewijzigde bestand op met een nieuwe naam. Zowel de
naam van het invoerbestand als de naam van het uitvoerbestand moeten aan de
gebruiker worden gevraagd. Zorg ervoor dat er een passend foutbericht wordt
weergegeven als zich een probleem voordoet bij het openen van één van de
bestanden.
"""

import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Je moet naam geven!")
        filename = input("Naam van file: ")
    else: 
        filename = sys.argv[1]
        try:
            with open(filename, "r") as fh:
                all_lines = fh.readlines()
                for line in all_lines:
                    if "#" in line:
                        index = line.index("#")
                        line = line[:index].rstrip() + "\n"
                    print(line, end="")
                with open("output.txt", "w") as fh:
                    fh.writelines(all_lines)
        except IOError:
            print("Er is een fout gegaan door systeem")