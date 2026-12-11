"""""Oefening 1
Op Unix gebaseerde besturingssystemen bevatten een tool met de naam head. Het
toont de eerste 10 regels van een bestand waarvan de naam is opgegeven als een
command-line argument. Schrijf een Python-programma met hetzelfde gedrag. Geef
een passend foutbericht weer als het door de gebruiker gevraagde bestand niet
bestaat, of als het command-line
argument wordt weggelaten."""

import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Je moet ook de naam van file geven")
    else: 
        filename = sys.argv[1]
        try: 
            with open(filename, "r") as fh:
                all_lines = fh.readlines(hint=10)
                for line in all_lines[:10]:
                    print(line, end="")
        except IOError:
            print("Er was een fout bij het openen van bestand")