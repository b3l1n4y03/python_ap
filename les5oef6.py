"""""Oefening 6
Schrijf een programma dat het word (of de words) weergeeft die het vaakst in
een bestand voorkomen. Je programma begint met het vragen van de naam van het
bestand dat moet ingelezen worden aan de gebruiker. Dan zou het elke regel in het
Python Programming - Labo 5 3
bestand moeten verwerken. Elke regel moet worden opgesplitst in words en alle
leestekens vóór of achter moeten uit elk word worden verwijderd. Je programma
negeert ook de hoofdletters bij het tellen hoe vaak elk word voorkomt: ‘Favoriet’ en
‘favoriet’ bvb zijn dus hetzelfde word.
"""

import sys

if __name__ == "__main__":
    signs = '''!"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~'''
    if len(sys.argv) < 2:
        filename = input("Titel: ")
    else:
        filename = sys.argv[1]

    word_count = {}
    try:
        with open(filename, 'r', encoding='utf-8') as bestand:
            for regel in bestand:
                words = regel.split()
                for word in words:
                    while len(word) > 0 and word[0] in signs:
                        word = word[1:]
                    while len(word) > 0 and word[-1] in signs:
                        word = word[:-1]
                    word = word.lower()
                    if word:
                        word_count[word] = word_count.get(word, 0) + 1

        if not word_count:
            print("Het bestand bevat geen words.")
            sys.exit(0)

        max_aantal = max(word_count.values())
        meest_voorkomende_words = [w for w, count in word_count.items() if count == max_aantal]

        print(f"Het word/de words die het vaakst voorkomen ({max_aantal} keer):")
        for w in meest_voorkomende_words:
            print(w)

    except FileNotFoundError:
        print(f"Fout: Bestand '{filename}' gevonden niet.")
    except IOError:
        print("Er is een fout opgetreden bij het lezen van het bestand.")
