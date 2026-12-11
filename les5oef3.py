"""""Oefening 3
Op Unix gebaseerde besturingssystemen bevatten doorgaans ook een tool
genaamd cat, een afkorting voor concatenate of samenvoegen. Het doel is om de
aaneenschakeling van een of meer bestanden weer te geven waarvan de namen
worden meegegeven als command-line argumenten. De bestanden worden
weergegeven in dezelfde volgorde als waarin ze zijn meegegeven. Maak een
Python-programma dat deze taak uitvoert. Je programma genereert ook een
passende foutmelding voor elk bestand dat niet kan worden weergegeven en gaat
vervolgens verder naar het volgende bestand. Geef een passend foutbericht weer
als het programma wordt gestart zonder het command-line argument(en).
"""

import sys

def cat(filenames):
    for filename in filenames:
        try:
            with open(filename, 'r') as file:
                print(file.read(), end='')
        except FileNotFoundError:
            print(f"Fout: bestand '{filename}' bestaat niet.")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Fout: er is geen bestand opgegeven als argument.")
    else:
        cat(sys.argv[1:])
