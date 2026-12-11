"""Oefening 2 
Ziehier de taxi-tarieven voor de stad Antwerpen: https://www.taxibedrijfantwerpen.be/prijs-taxi-antwerpen-kost-taxi-antwerpen/.
Schrijf een functie die de afgelegde afstand (in kilometers) als parameter neemt, 
alsook ook andere nodige parameters (weekend, nacht, luchthaven) om de juiste prijs zoals je die op de site geafficheerd ziet te kunnen berekenen. 
Als resultaat geeft de functie de kostprijs van de rit terug. Schrijf binnen een main-functie een programma dat de functie demonstreert. 
Gebruik constanten om de tariefonderdelen weer te geven.

- € 5.00 instapgeld een € 55,00 wachtgeld per uur

– Tussen 22u en 6u €2.50 nachttoeslag

– Weekendtarief van toepassing van vrijdag 22u00 tot maandag 06u00

Start € 5.00 daarna € 2.50 per km

tARIEF b (mINIBUS, wEEKEND,
Evenement)
 

Start € 10,00 daarna € 3.50 per km

tARIEF c (lUCHTHAVENVERVOER)
Antwerpen – zaventem

50 km inbegrepen, Antwerpen – Zaventem. Bestelde ritten Zaventem – Antwerpen

€85,00

€2,50 / Na 50 km

"""

standaard_tarief = 2.50
weekend_tarief = 3.50
luchthaven = 85
luchthaven_na_50_km = 2.50
instap_standaard = 5
instap_weekend = 10

def taxi(kind, distance_in_km):
    assert kind in ["standard", "weekend", "airport"], f"Unsupported texi ride type: {kind}"
    match kind:
        case "standard":
            return instap_standaard + distance_in_km * standaard_tarief
        case "weekend":
            return instap_weekend + distance_in_km * weekend_tarief
        case _:
            return luchthaven + max([distance_in_km - 50, 0]) *2.5

if __name__ == "__main__":
    kind = input("Welke tarieven wil je?\n")
    km = float(input("Wat is de afstand dat je wilt rijden?\n"))
    
    print(f"Het bedrag is €{taxi(kind, km)}")
