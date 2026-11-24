# Testovací případy – Správce úkolů

**Testovaný program:** Správce úkolů  
**Testované funkce:** `hlavni_menu()`, `pridat_ukol()`, `zobrazit_ukoly()`, `odstranit_ukol()`, `precisluj()`

---

## TC-01 – Ukončení programu z hlavního menu

- **Popis:** Ověření, že volba `4` v hlavním menu správně ukončí program.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. Spusťte program.
  2. V hlavním menu zadejte `4`.
  3. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Konec programu.` a ukončí hlavní smyčku.
- **Skutečný výsledek:** Program vypsal `Konec programu.` a ukončil se.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správné ukončení programu prostřednictvím hlavního menu.

## TC-02 – Zadání neplatné volby v hlavním menu

- **Popis:** Ověření reakce programu na zadání jiné hodnoty než `1`, `2`, `3` nebo `4`.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. Spusťte program.
  2. V hlavním menu zadejte například `5`.
  3. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazí hlavní menu.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazil hlavní menu.
- **Stav:** Pass
- **Poznámky:** Doporučuje se ověřit také zadání textu, například `abc`, a záporného čísla.

## TC-03 – Přidání úkolu a ověření jeho zobrazení

- **Popis:** Ověření, že se nový úkol správně uloží do seznamu.
- **Vstupní podmínky:** Program je spuštěný. Seznam úkolů může být prázdný.
- **Kroky testu:**
  1. V hlavním menu zvolte `1`.
  2. Zadejte název úkolu, například `Nakoupit`.
  3. Zadejte popis úkolu, například `Koupit mléko a chleba`.
  4. Po návratu do hlavního menu zvolte `2`.
  5. Zkontrolujte zobrazený seznam úkolů.
- **Očekávaný výsledek:** Program úkol přidá a funkce `zobrazit_ukoly()` jej zobrazí ve formátu `1. Nakoupit - Koupit mléko a chleba`.
- **Skutečný výsledek:** Program úkol přidal a výstup funkce zobrazil `Seznam úkolů: 1. Nakoupit - Koupit mléko a chleba`.
- **Stav:** Pass
- **Poznámky:** Test ověřuje práci funkcí `pridat_ukol()` a `zobrazit_ukoly()`.

## TC-04 – Zadání prázdného názvu úkolu

- **Popis:** Ověření, že program nepovolí přidání úkolu s prázdným názvem.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu stiskněte Enter bez zadání textu.
  2. Zadejte libovolný popis úkolu.
  3. Sledujte reakci programu.
  4. Pokud program požádá o opakované zadání, zadejte platný název i popis.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádá si opětovné zadání názvu i popisu. Prázdný úkol nepřidá.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádal si opětovné zadání hodnot. Prázdný úkol nezapsal.
- **Stav:** Pass
- **Poznámky:** Obdobně je vhodné samostatně ověřit prázdný popis úkolu. 

## TC-05 – Zobrazení prázdného seznamu úkolů

- **Popis:** Ověření správného zobrazení úkolů, pokud seznam neobsahuje žádné úkoly.
- **Vstupní podmínky:** Seznam `ukoly` je prázdný.
- **Kroky testu:**
  1. Spusťte program.
  2. V hlavním menu zvolte `2`.
  3. Sledujte výstup programu.
- **Očekávaný výsledek:** Program vypíše `Seznam úkolů je prázdný.` a vrátí se do hlavního menu.
- **Skutečný výsledek:** Program vypsal `Seznam úkolů je prázdný.` a vrátil se do hlavního menu.
- **Stav:** Pass
- **Poznámky:** Test ověřuje ošetření prázdného seznamu bez vyvolání chyby.

## TC-06 – Zrušení přidávání úkolu a návrat do hlavního menu

- **Popis:** Ověření, zda lze během přidávání úkolu operaci zrušit a vrátit se do hlavního menu bez přidání úkolu.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. V hlavním menu zvolte `1`.
  2. Na výzvu k zadání názvu nebo popisu úkolu se pokuste přidávání zrušit, například zadáním příkazu `zrušit`.
  3. Ověřte, zda se program vrátí do hlavního menu.
  4. Zvolte `2` a zkontrolujte, zda nebyl přidán žádný úkol.
- **Očekávaný výsledek:** Uživatel může přidávání úkolu zrušit a vrátit se do hlavního menu bez uložení nového úkolu.
- **Skutečný výsledek:** Program aktuálně nenabízí možnost zrušení. Po zadání textu `zrušit` jej vyhodnotí jako běžný název nebo popis úkolu.
- **Stav:** Fail
- **Poznámky:** Funkce `pridat_ukol()` nemá implementovanou možnost návratu do hlavního menu.

## TC-07 – Přečíslování úkolů po odstranění úkolu

- **Popis:** Ověření, že se zbývající úkoly po odstranění úkolu správně přečíslují.
- **Vstupní podmínky:** Seznam obsahuje alespoň tři úkoly:
  - `1. Úkol 1 - Popis 1`
  - `2. Úkol 2 - Popis 2`
  - `3. Úkol 3 - Popis 3`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu zadejte `2`.
  3. Potvrďte stisknutím klávesy Enter.
  4. V hlavním menu zvolte `2`.
  5. Zkontrolujte výsledný seznam.
- **Očekávaný výsledek:** Druhý úkol je odstraněn a zbývající úkoly jsou přečíslovány:
  - `1. Úkol 1 - Popis 1`
  - `2. Úkol 3 - Popis 3`
- **Skutečný výsledek:** Úkol 2 byl odstraněn a zbývající úkoly byly přečíslovány.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `precisluj()` po odstranění položky ze seznamu.

## TC-08 – Odstranění neexistujícího úkolu

- **Popis:** Ověření reakce programu při pokusu odstranit úkol s číslem, které v seznamu neexistuje.
- **Vstupní podmínky:** Seznam obsahuje alespoň jeden úkol.
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Zadejte číslo, které je mimo rozsah existujících úkolů, například `5`, pokud seznam obsahuje pouze tři úkoly.
  3. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Úkol s tímto číslem neexistuje.` a vrátí se do hlavního menu. Seznam úkolů zůstane beze změny.
- **Skutečný výsledek:** Program vypsal `Úkol s tímto číslem neexistuje.` a vrátil se do hlavního menu. Seznam úkolů zůstal beze změny.
- **Stav:** Pass
- **Poznámky:** Test ověřuje validaci zadaného čísla a ochranu seznamu před nechtěným odstraněním položky.

## TC-09 – Přidání úkolu po odstranění jiného úkolu

- **Popis:** Ověření, že se po odstranění úkolu správně určí číslo nově přidaného úkolu a zobrazí se správné potvrzovací hlášení.
- **Vstupní podmínky:** Program je spuštěný a seznam `ukoly` je prázdný.
- **Kroky testu:**
  1. Spusťte program.
  2. V hlavním menu zvolte `1` a postupně přidejte tři úkoly:
     - Název `Úkol 1`, popis `Popis 1`.
     - Název `Úkol 2`, popis `Popis 2`.
     - Název `Úkol 3`, popis `Popis 3`.
  3. V hlavním menu zvolte `3`.
  4. Zadejte číslo `2` a potvrďte Enterem.
  5. V hlavním menu zvolte `2` a ověřte, že v seznamu zůstaly dva úkoly přečíslované jako `1` a `2`.
  6. V hlavním menu zvolte `1`.
  7. Jako název nového úkolu zadejte `Úkol 3` a jako popis `Nový popis 3`.
  8. Sledujte potvrzovací hlášení.
  9. V hlavním menu zvolte `2` a ověřte výsledný seznam.
- **Očekávaný výsledek:** Po odstranění druhého úkolu zůstanou v seznamu původní první a třetí úkol, přečíslované na `1` a `2`. Nově přidaný úkol bude mít číslo `3`. Program vypíše `Úkol 'Úkol 3' byl přidán.` a výsledný seznam bude obsahovat tři úkoly očíslované od `1` do `3`.
- **Skutečný výsledek:** Program správně přečísloval úkoly od `1` do `3`.
- **Stav:** Pass
- **Poznámky:** Test začíná s prázdným seznamem a ověřuje celý postup: přidání tří úkolů, odstranění druhého úkolu, přečíslování zbývajících položek a následné přidání nového úkolu. Aktuální kód počítá číslo nového úkolu pomocí `len(ukoly) + 1`, takže po odstranění druhého úkolu ze tří by nově přidaný úkol měl dostat číslo `3`.

