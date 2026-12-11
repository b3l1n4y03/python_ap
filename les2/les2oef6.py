"""""Oefening 6
Het jaar kent 4 seizoenen. De weerkundige overgang varieert elk jaar een beetje,
maar wij gebruiken hier volgende data: lente (vanaf 20 maart), zomer (vanaf 21 juni),
herfst (vanaf 22 september), winter (vanaf 21 december). Schrijf een programma dat
een maand en een dag vraagt aan de gebruiker. De gebruiker voert de naam van
maand in als string en daarna de dag van de maand als integer. Je programma geeft
dan het seizoen terug dat bij deze ingegeven datum hoort."""

maand = str(input("Welke maand kies je?\n"))
dag = int(input("Welke dag kies je?\n"))

if (maand == "maart" and dag >= 20) or maand in ["april", "mei"] or (maand == "juni" and dag < 21):
    seizoen = "lente"
elif (maand == "juni" and dag >= 21) or maand in ["juli", "augustus"] or (maand == "september" and dag < 22):
    seizoen = "zomer"
elif (maand == "september" and dag >= 22) or maand in ["oktober", "november"] or (maand == "december" and dag < 21):
    seizoen = "herfst"
elif (maand == "december" and dag >= 21) or maand in ["januari", "februari"] or (maand == "maart" and dag < 20):
    seizoen = "winter"
else:
    seizoen = "Ongeldige datum"

print(f"Dit is {seizoen} tijd.")
