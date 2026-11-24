ukoly = []
menu = "Správce úkolů - Hlavní menu\n1. Přidat nový úkol\n2. Zobrazit všechny úkoly\n3. Odstranit úkol\n4. Konec programu\nVyberte možnost (1-4): "

# funkce hlavní menu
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
            return
        else:
            print("\nZadal/a jste špatnou volbu, zkuste to znovu\n")

# funkce přidat úkol
def pridat_ukol():
    ukol = input("\nZadejte název úkolu: ")
    popis = input("Zadejte popis úkolu: ")
    print("\n")
    while not ukol or not popis:
        print("Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.\n")
        ukol = input("Zadejte název úkolu: ")
        popis = input("Zadejte popis úkolu: ")
    cislo_ukolu = len(ukoly) + 1
    ukoly.append(f"{cislo_ukolu}. {ukol} - {popis}")
    print(f"Úkol 'Úkol {cislo_ukolu}' byl přidán.\n")
    
      
# funkce zobrazit úkoly
def zobrazit_ukoly():
    if not ukoly:
        print("\nSeznam úkolů je prázdný.\n")
        return
    else:
        print("\nSeznam úkolů:\n")
        for u in ukoly:
            print(u)
        print()

# funkce odstranit úkol
def odstranit_ukol():
    if not ukoly:
        print("\nSeznam úkolů je prázdný.\n")
        return
    print("\nSeznam úkolů:\n")
    for u in ukoly:
        print(u)
    print()
    try:
        cislo = int(input("Zadejte číslo úkolu, který chcete odstranit: "))
    except ValueError:
        print("\nZadejte prosím číslo.\n")
        return
    if 1 <= cislo <= len(ukoly):
        ukoly.pop(cislo - 1)
        precisluj()
        print(f"\nÚkol č. {cislo} byl odstraněn.\n")
        return
    else:
        print("\nÚkol s tímto číslem neexistuje.\n")
        return

    
# funkce přečíslování úkolů
def precisluj():
    global ukoly
    ukoly = [
        f"{i}. {u.split('. ', 1)[1]}"
        for i, u in enumerate(ukoly, 1)
    ]

# funkce main
if __name__ == "__main__":
    hlavni_menu()

