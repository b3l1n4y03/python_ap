"""""Oefening 2
Op Unix gebaseerde besturingssystemen bevatten doorgaans ook een tool met de
naam tail. Het toont de laatste 10 regels van een bestand waarvan de naam is
opgegeven als een command-line argument. Schrijf een Python-programma met
hetzelfde gedrag. Geef een passend foutbericht weer als het door de gebruiker
gevraagde bestand niet bestaat of als het command-line argument wordt
weggelaten. Er zijn verschillende benaderingen die kunnen worden gevolgd om dit
probleem op te lossen.
Een optie is om de volledige inhoud van het bestand in een lijst te laden en
vervolgens de laatste 10 elementen weer te geven. Een andere optie is om de
inhoud van het bestand twee keer te lezen, een keer om de regels te tellen en een
tweede keer om de laatste 10 regels weer te geven. Beide oplossingen zijn echter
ongewenst bij het werken met grote bestanden. Er bestaat een andere oplossing
waarbij u het bestand slechts één keer hoeft te lezen en slechts 10 regels uit het
bestand tegelijk hoeft op te slaan. Voor een extra uitdaging, ontwikkel een dergelijke
oplossing.
"""

import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Je moet ook de naam van file geven")
    else: 
        filename = sys.argv[1]
        try: 
            with open(filename, "r") as fh:
                line_buffer: list[str] = []
                line = fh.readline()
                while line:
                    if len(line_buffer) == 10:
                        del line_buffer[0]
                    line_buffer.append(line)
                    line = fh.readline()
                for line in line_buffer:
                    print(line, end="")
        except IOError:
            print("Er was een fout bij het openen van bestand")