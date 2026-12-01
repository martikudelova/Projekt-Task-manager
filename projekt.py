
ukoly = []

menu = (
    "Správce úkolů - Hlavní menu\n"
    "1. Přidat nový úkol\n"
    "2. Zobrazit všechny úkoly\n"
    "3. Odstranit úkol\n"
    "4. Konec programu\n"
    "Vyberte možnost (1-4): "
)


# Funkce hlavního menu
def hlavni_menu():
    while True:
        volba = input(menu).strip()

        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("\nKonec programu.\n")
            break
        else:
            print("\nZadal/a jste špatnou volbu, zkuste to znovu\n")


# Funkce pro přidání úkolu
def pridat_ukol():
    ukol = input("\nZadejte název úkolu: ").strip()
    popis = input("Zadejte popis úkolu: ").strip()

    while not ukol or not popis:
        print("Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.\n")
        ukol = input("Zadejte název úkolu: ").strip()
        popis = input("Zadejte popis úkolu: ").strip()

    ukoly.append({
        "nazev": ukol,
        "popis": popis
    })

    print(f"\nÚkol '{ukol}' byl přidán.\n")


# Společná funkce pro výpis úkolů
def vypis_ukoly():
    print("\nSeznam úkolů:\n")

    for i, u in enumerate(ukoly, 1):
        print(f"{i}. {u['nazev']} - {u['popis']}")

    print()


# Funkce pro zobrazení úkolů
def zobrazit_ukoly():
    if not ukoly:
        print("\nChyba, seznam úkolů je prázdný.\n")
        return

    vypis_ukoly()


# Funkce pro odstranění úkolu
def odstranit_ukol():
    if not ukoly:
        print("\nChyba, seznam úkolů je prázdný.\n")
        return

    vypis_ukoly()

    try:
        cislo = int(input("Zadejte číslo úkolu, který chcete odstranit: "))
    except ValueError:
        print("\nZadejte prosím platné číslo úkolu.\n")
        return

    if 1 <= cislo <= len(ukoly):
        odstraneny_ukol = ukoly.pop(cislo - 1)
        print(
            f"\nÚkol '{odstraneny_ukol['nazev']}' byl odstraněn.\n"
        )
        return

    print("\nÚkol s tímto číslem neexistuje.\n")


# Spuštění programu
if __name__ == "__main__":
    hlavni_menu()
