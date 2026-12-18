
# Aanmeldingen opslaan
aanmeldingen = set()

# Playlist opslaan
playlist = []

# Status van personen opslaan
status = {}


# Menu tonen
def toon_menu():
    print("\n===== SCHOOLFEEST =====")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg muziek toe")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


# Optie 1: Aanmeldingen registreren
def registreer_aanmeldingen():
    namen = input("Voer namen in (gescheiden door komma's): ")

    namen = namen.split(",")

    for naam in namen:
        naam = naam.strip()

        if naam not in aanmeldingen:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld!")
        else:
            print(naam, "is al aangemeld!")


# Optie 2: Aanmeldingen bekijken
def bekijk_aanmeldingen():
    print("\n===== AANGEMELDE PERSONEN =====")

    if len(aanmeldingen) == 0:
        print("Er zijn nog geen personen aangemeld.")
    else:
        for naam in aanmeldingen:
            print("-", naam)


# Optie 3: Muziek toevoegen
def voeg_muziek_toe():
    titel = input("Wat is de titel van het liedje? ")
    artiest = input("Wie is de artiest? ")

    playlist.append((artiest, titel))

    print(titel, "van", artiest, "is toegevoegd aan de playlist!")

# Optie 4: Playlist bekijken
def bekijk_playlist():
    print("\n===== PLAYLIST =====")

    if len(playlist) == 0:
        print("Er staan nog geen liedjes in de playlist.")
    else:
        for artiest, titel in playlist:
            print(titel, "-", artiest)

# Optie 5: Betaling verwerken
def verwerk_betaling():
    naam = input("Van wie wil je de betaling verwerken? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print(naam, "heeft betaald!")
    else:
        print(naam, "is niet aangemeld!")
# Optie 6: Aanwezigheid verwerken
def verwerk_aanwezigheid():
    naam = input("Van wie wil je de aanwezigheid verwerken? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(naam, "is aanwezig!")
    else:
        print(naam, "is niet aangemeld!")
# Optie 7: Status bekijken
def bekijk_status():
    print("\n===== STATUS =====")

    if len(status) == 0:
        print("Er is nog geen status beschikbaar.")
    else:
        for naam, (betaald, aanwezig) in status.items():
            betaald_str = "Ja" if betaald else "Nee"
            aanwezig_str = "Ja" if aanwezig else "Nee"
            print(f"- {naam}: Betaald: {betaald_str}, Aanwezig: {aanwezig_str}")
# Hoofdmenu
while True:
    toon_menu()

    keuze = input("Kies een optie: ")

    match keuze:
        case "1":
            registreer_aanmeldingen()

        case "2":
            bekijk_aanmeldingen()

        case "3":
            voeg_muziek_toe()

        case "4":
            bekijk_playlist()

        case "5":
            verwerk_betaling()

        case "6":
            verwerk_aanwezigheid()

        case "7":
            bekijk_status()

        case "8":
            print("Programma afgesloten!")
            break

        case _:
            print("Ongeldige keuze!")
