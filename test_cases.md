# Testovací případy – Správce úkolů

**Testovaný program:** Správce úkolů  
**Testované funkce:** `hlavni_menu()`, `pridat_ukol()`, `zobrazit_ukoly()`, `odstranit_ukol()`

---

## TC-01 – Ukončení programu z hlavního menu

- **Popis:** Ověření, že volba `4` v hlavním menu správně ukončí program.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. V hlavním menu zadejte `4`.
  2. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Konec programu.` a ukončí hlavní smyčku.
- **Skutečný výsledek:** Program vypsal `Konec programu.` a ukončil se.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správné ukončení programu prostřednictvím hlavního menu.

## TC-02 – Zadání číselné volby mimo rozsah 1-4 v hlavním menu

- **Popis:** Ověření reakce programu na zadání jiné hodnoty než `1`, `2`, `3` nebo `4`.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. V hlavním menu zadejte například `5`.
  2. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazí hlavní menu.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazil hlavní menu.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správné fungování volby v hlavním menu.

## TC-03 – Zadání volby záporného čísla v hlavním menu

- **Popis:** Ověření reakce programu na zadání jiné hodnoty než `1`, `2`, `3` nebo `4`.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. V hlavním menu zadejte například `-2`.
  2. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazí hlavní menu.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazil hlavní menu.
- **Stav:** Pass
- **Poznámky:** Ověření, že program odmítne záporné číslo jako neplatnou volbu v hlavním menu.

## TC-04 – Zadání textové hodnoty `abc` v hlavním menu

- **Popis:** Ověření reakce programu na zadání jiné hodnoty než `1`, `2`, `3` nebo `4`.
- **Vstupní podmínky:** Program je spuštěný a zobrazuje hlavní menu.
- **Kroky testu:**
  1. V hlavním menu zadejte například `abc`.
  2. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazí hlavní menu.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste špatnou volbu, zkuste to znovu` a znovu zobrazil hlavní menu.
- **Stav:** Pass
- **Poznámky:** Ověření, že program odmítne textovou hodnotu jako neplatnou volbu v hlavním menu.

## TC-05 – Přidání nového úkolu

- **Popis:** Ověření, že se nový úkol přidal do seznamu.
- **Vstupní podmínky:** Program je spuštěný. Seznam úkolů může být prázdný.
- **Kroky testu:**
  1. V hlavním menu zvolte `1`.
  2. Zadejte název úkolu, například `Nakoupit`.
  3. Zadejte popis úkolu, například `Koupit mléko a chleba`.
- **Očekávaný výsledek:** Program vypíše hlášku `Úkol 'Nakoupit' byl přidán.`
- **Skutečný výsledek:** Program vypsal hlášku `Úkol 'Nakoupit' byl přidán.`
- **Stav:** Pass
- **Poznámky:** Test ověřuje práci funkce `pridat_ukol()`.

## TC-06 – Zadání prázdného názvu úkolu

- **Popis:** Ověření, že program nepovolí přidání úkolu s prázdným názvem.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu stiskněte Enter bez zadání textu.
  2. Zadejte platný popis úkolu a stiskněte Enter.
  3. Sledujte reakci programu.
  4. Pokud program požádá o opakované zadání, zadejte platný název i popis.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádá si opětovné zadání názvu i popisu. Prázdný úkol nepřidá.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádal si opětovné zadání hodnot. Prázdný úkol nezapsal.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou práci funkce `pridat_ukol()`.

## TC-07 – Zadání prázdného popisu úkolu

- **Popis:** Ověření, že program nepovolí přidání úkolu s prázdným popisem.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Zadejte platný název úkolu a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu stiskněte Enter bez zadání textu.
  3. Sledujte reakci programu.
  4. Pokud program požádá o opakované zadání, zadejte platný název i popis.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádá si opětovné zadání názvu i popisu. Prázdný úkol nepřidá.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádal si opětovné zadání hodnot. Prázdný úkol nezapsal.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou práci funkce `pridat_ukol()`.

## TC-08 – Zadání mezer v názvu úkolu

- **Popis:** Ověření, že program nepovolí přidání úkolu názvem tvořeným pouze mezerami.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu vyplňte pouze 3 mezery a stiskněte Enter.
  2. Zadejte platný popis úkolu a stiskněte Enter.
  3. Sledujte reakci programu.
  4. Pokud program požádá o opakované zadání, zadejte platný název i popis.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádá si opětovné zadání názvu i popisu. Prázdný úkol nepřidá.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádal si opětovné zadání hodnot. Prázdný úkol nezapsal.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou práci funkce `pridat_ukol()`.

## TC-09 – Zadání mezer v popisu úkolu

- **Popis:** Ověření, že program nepovolí přidání úkolu s popisem tvořeným pouze mezerami.
- **Vstupní podmínky:** Program je spuštěný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Zadejte platný název úkolu a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu vyplňte pouze 3 mezery a stiskněte Enter.
  3. Sledujte reakci programu.
  4. Pokud program požádá o opakované zadání, zadejte platný název i popis.
- **Očekávaný výsledek:** Program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádá si opětovné zadání názvu i popisu. Prázdný úkol nepřidá.
- **Skutečný výsledek:** Program vypsal `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a vyžádal si opětovné zadání hodnot. Prázdný úkol nezapsal.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou práci funkce `pridat_ukol()`.

## TC-10 – Zadání platného názvu a popisu s mezerami na začátku a konci

- **Popis:** Ověření, že program odstraní přebytečné mezery na začátku a konci názvu i popisu úkolu.
- **Vstupní podmínky:** Program je spuštěný, seznam úkolů je prázdný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu zadejte `   Nakoupit   ` a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu zadejte `   Koupit mléko   ` a stiskněte Enter.
  3. V hlavním menu zvolte `2`.
  4. Zkontrolujte zobrazený seznam úkolů.
- **Očekávaný výsledek:** Program úkol úspěšně přidá s hláškou `Úkol 'Nakoupit' byl přidán.`. Při zobrazení seznamu vypíše:
  `1. Nakoupit - Koupit mléko`
- **Skutečný výsledek:** Program úkol úspěšně přidal, odstranil přebytečné mezery na začátku a konci názvu i popisu a zobrazil po přidání správnou hlášku `Úkol 'Nakoupit' byl přidán.`. Po zobrazení seznamu úkolů vypsal:
  `1. Nakoupit - Koupit mléko`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost metody `.strip()` ve funkci `pridat_ukol()`.

## TC-11 – Zadání speciálních znaků a diakritiky v názvu a popisu úkolu

- **Popis:** Ověření, že program správně přijme, uloží a zobrazí speciální znaky a českou diakritiku v názvu i popisu úkolu.
- **Vstupní podmínky:** Program je spuštěný, seznam úkolů je prázdný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu zadejte `Nákup #1 & úklid!` a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu zadejte `Koupit mléko, vejce (10 ks) a chleba.` a stiskněte Enter.
  3. V hlavním menu zvolte `2`.
  4. Zkontrolujte zobrazený seznam úkolů.
- **Očekávaný výsledek:** Program úkol úspěšně přidá s hláškou `Úkol 'Nákup #1 & úklid!' byl přidán.` a správně zobrazí všechny zadané znaky:
`1. Nákup #1 & úklid! - Koupit mléko, vejce (10 ks) a chleba.`
- **Skutečný výsledek:** Program úkol úspěšně přidal s hláškou `Úkol 'Nákup #1 & úklid!' byl přidán.` a správně zobrazil speciální znaky i diakritiku v názvu a popisu.
`1. Nákup #1 & úklid! - Koupit mléko, vejce (10 ks) a chleba.`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správné zpracování textových vstupů obsahujících speciální znaky a diakritiku.

## TC-12 – Zadání čísel v názvu a popisu úkolu

- **Popis:** Ověření, že program správně přijme a zobrazí číselné hodnoty obsažené v názvu a popisu úkolu.
- **Vstupní podmínky:** Program je spuštěný, seznam úkolů je prázdný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu zadejte `Projekt 2026` a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu zadejte `Dokončit úkol č. 15 do 31.12.2026.` a stiskněte Enter.
  3. V hlavním menu zvolte `2`.
  4. Zkontrolujte zobrazený seznam úkolů.
- **Očekávaný výsledek:** Program úkol úspěšně přidá s hláškou `Úkol 'Projekt 2026' byl přidán.` a správně zobrazí všechna čísla v názvu i popisu:
`1. Projekt 2026 - Dokončit úkol č. 15 do 31.12.2026.`
- **Skutečný výsledek:** Program úkol úspěšně přidal s hláškou `Úkol 'Projekt 2026' byl přidán.` a správně zobrazil všechna čísla v názvu i popisu. Číselné hodnoty v textu neovlivnily pořadové číslování úkolu.
`1. Projekt 2026 - Dokončit úkol č. 15 do 31.12.2026.`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správné oddělení pořadového čísla úkolu od číselných hodnot v jeho názvu a popisu.

## TC-13 – Opakované zadání neplatných hodnot při přidávání úkolu

- **Popis:** Ověření, že program opakovaně vyžaduje zadání názvu a popisu, dokud uživatel nezadá obě platné hodnoty.
- **Vstupní podmínky:** Program je spuštěný, seznam úkolů je prázdný a uživatel zvolil v hlavním menu možnost `1`.
- **Kroky testu:**
  1. Na výzvu k zadání názvu úkolu zadejte pouze 3 mezery a stiskněte Enter.
  2. Na výzvu k zadání popisu úkolu stiskněte Enter bez zadání textu.
  3. Po zobrazení chybové hlášky zadejte znovu prázdný název a popis tvořený pouze mezerami.
  4. Po opětovném zobrazení chybové hlášky zadejte platný název `Sport` a popis `Jít běhat`.
  5. V hlavním menu zvolte `2`.
  6. Zkontrolujte výsledný seznam úkolů.
- **Očekávaný výsledek:** Po každém neplatném zadání program vypíše `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.` a znovu vyžádá zadání názvu i popisu. Po zadání platných hodnot program úkol přidá pouze jednou. V seznamu se zobrazí:
`1. Sport - Jít běhat`
- **Skutečný výsledek:** Program opakovaně vyžádal zadání hodnot pomocí hlášky `Zadal/a jste prázdný vstup. Zadejte hodnoty znovu.`, dokud nebyl zadán platný název i popis. Následně přidal úkol pouze jednou.
`1. Sport - Jít běhat`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost validační smyčky ve funkci `pridat_ukol()`.

## TC-14 – Přidání duplicitního úkolu

- **Popis:** Ověření, že program umožňuje přidat více úkolů se stejným názvem i popisem a zobrazuje je jako samostatné položky.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů je prázdný.
- **Kroky testu:**
  1. V hlavním menu zvolte `1`.
  2. Zadejte název úkolu `Nakoupit` a popis `Koupit mléko`.
  3. Po přidání úkolu znovu v hlavním menu zvolte `1`.
  4. Zadejte stejný název `Nakoupit` a stejný popis `Koupit mléko`.
  5. V hlavním menu zvolte `2`.
  6. Zkontrolujte zobrazený seznam úkolů.
- **Očekávaný výsledek:** Program umožní přidat oba úkoly se stejným názvem i popisem. Při zobrazení seznamu vypíše:
`1. Nakoupit - Koupit mléko`
`2. Nakoupit - Koupit mléko`
- **Skutečný výsledek:** Program umožnil přidat oba duplicitní úkoly. 
`1. Nakoupit - Koupit mléko`
`2. Nakoupit - Koupit mléko`
- **Stav:** Pass
- **Poznámky:** Test ověřuje, že program dovoluje přidat více úkolů se stejným názvem i popisem.

## TC-15 – Zobrazení prázdného seznamu úkolů

- **Popis:** Ověření správného zobrazení úkolů, pokud seznam neobsahuje žádné úkoly.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů je prázdný.
- **Kroky testu:**
  1. V hlavním menu zvolte `2`.
  2. Sledujte výstup programu.
- **Očekávaný výsledek:** Program vypíše `Chyba, seznam úkolů je prázdný.` a vrátí se do hlavního menu.
- **Skutečný výsledek:** Program vypsal `Chyba, seznam úkolů je prázdný.` a vrátil se do hlavního menu.
- **Stav:** Pass
- **Poznámky:** Test ověřuje ošetření prázdného seznamu bez vyvolání chyby.

## TC-16 – Zobrazení seznamu úkolů se třemi položkami

- **Popis:** Ověření správného zobrazení seznamu úkolů se třemi položkami.
- **Vstupní podmínky:** Program je spuštěný a seznam obsahuje alespoň tři úkoly:
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
  - `3. Zavolat - Zavolat lékaři`
- **Kroky testu:**
  1. V hlavním menu zvolte `2`.
  2. Sledujte výstup programu.
- **Očekávaný výsledek:** Program vypíše
`Seznam úkolů:`

`1. Nakoupit - Koupit mléko`
`2. Uklidit - Vysát obývák`
`3. Zavolat - Zavolat lékaři`
 a vrátí se do hlavního menu.
- **Skutečný výsledek:** Program vypsal správnou hlášku se správnými položkami v seznamu a vrátil se do hlavního menu.
`Seznam úkolů:`

`1. Nakoupit - Koupit mléko`
`2. Uklidit - Vysát obývák`
`3. Zavolat - Zavolat lékaři`
- **Stav:** Pass
- **Poznámky:** Test ověřuje zobrazení seznamu úkolů bez chyb.

## TC-17 – Odstranění prvního úkolu

- **Popis:** Ověření, že lze odstranit první úkol ze seznamu a zbývající úkoly se správně přečíslují.
- **Vstupní podmínky:** Program je spuštěný a seznam obsahuje alespoň tři úkoly:
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
  - `3. Zavolat - Zavolat lékaři`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `1`.
  3. Potvrďte stisknutím klávesy Enter.
  4. V hlavním menu zvolte `2`.
  5. Zkontrolujte výsledný seznam.
- **Očekávaný výsledek:** První úkol je odstraněn s hláškou `Úkol 'Nakoupit' byl odstraněn.` a zbývající úkoly jsou přečíslovány:
  - `1. Uklidit - Vysát obývák`
  - `2. Zavolat - Zavolat lékaři`
- **Skutečný výsledek:** Úkol 'Nakoupit' byl odstraněn, zobrazila se správná hláška a zbývající úkoly byly přečíslovány.
  - `1. Uklidit - Vysát obývák`
  - `2. Zavolat - Zavolat lékaři`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-18 – Odstranění prostředního úkolu

- **Popis:** Ověření, že se odstraní prostřední úkol a zbývající úkoly se správně přečíslují.
- **Vstupní podmínky:** Program je spuštěný a seznam obsahuje alespoň tři úkoly:
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
  - `3. Zavolat - Zavolat lékaři`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `2`.
  3. Potvrďte stisknutím klávesy Enter.
  4. V hlavním menu zvolte `2`.
  5. Zkontrolujte výsledný seznam.
- **Očekávaný výsledek:** Druhý úkol je odstraněn s hláškou `Úkol 'Uklidit' byl odstraněn.` a zbývající úkoly jsou přečíslovány:
  - `1. Nakoupit - Koupit mléko`
  - `2. Zavolat - Zavolat lékaři`
- **Skutečný výsledek:** Úkol `Uklidit - Vysát obývák` byl odstraněn, zobrazila se správná hláška a zbývající úkoly byly přečíslovány.
  - `1. Nakoupit - Koupit mléko`
  - `2. Zavolat - Zavolat lékaři`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-19 – Odstranění posledního úkolu

- **Popis:** Ověření odstranění posledního úkolu.
- **Vstupní podmínky:** Program je spuštěný a seznam obsahuje alespoň tři úkoly:
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
  - `3. Zavolat - Zavolat lékaři`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `3`.
  3. Potvrďte stisknutím klávesy Enter.
  4. V hlavním menu zvolte `2`.
  5. Zkontrolujte výsledný seznam.
- **Očekávaný výsledek:** Úkol je odstraněn s hláškou `Úkol 'Zavolat' byl odstraněn.` a zbývající úkoly zůstávají:
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
- **Skutečný výsledek:** Úkol `Zavolat - Zavolat lékaři` byl odstraněn, zobrazila se správná hláška a zůstaly správné úkoly.
  - `1. Nakoupit - Koupit mléko`
  - `2. Uklidit - Vysát obývák`
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-20 – Odstranění jediného úkolu

- **Popis:** Ověření reakce programu při odstranění jediného úkolu v seznamu.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů obsahuje jeden úkol:
  - `1. Nakoupit - Koupit mléko`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `1`.
  3. Potvrďte stisknutím klávesy Enter.
  4. V hlavním menu zvolte `2`.
  5. Zkontrolujte reakci programu.
- **Očekávaný výsledek:** Úkol je odstraněn s hláškou `Úkol 'Nakoupit' byl odstraněn.` a vrátí se do hlavního menu. Po volbě Zobrazení všech úkolů `2` se zobrazí hláška `Chyba, seznam úkolů je prázdný.`
- **Skutečný výsledek:** Úkol 'Nakoupit' byl odstraněn, program reagoval správně a zobrazil správné hlášky `Úkol 'Nakoupit' byl odstraněn.` a `Chyba, seznam úkolů je prázdný.`.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-21 – Odstranění neexistujícího úkolu

- **Popis:** Ověření reakce programu při pokusu odstranit úkol s číslem, které v seznamu neexistuje.
- **Vstupní podmínky:** Program je spuštěný a seznam obsahuje jeden úkol.
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Zadejte číslo, které je mimo rozsah stávajících úkolů, například `5`.
  3. Potvrďte stisknutím klávesy Enter.
- **Očekávaný výsledek:** Program vypíše `Úkol s tímto číslem neexistuje.` a vrátí se do hlavního menu. Seznam úkolů zůstane beze změny.
- **Skutečný výsledek:** Program vypsal `Úkol s tímto číslem neexistuje.` a vrátil se do hlavního menu. Seznam úkolů zůstal beze změny.
- **Stav:** Pass
- **Poznámky:** Test ověřuje validaci zadaného čísla a ochranu seznamu před nechtěným odstraněním položky.

## TC-22 – Odstranění úkolu nad prázdným seznamem

- **Popis:** Ověření reakce programu při pokusu odstranit úkol, když je seznam úkolů prázdný.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů je prázdný.
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Sledujte reakci programu.
- **Očekávaný výsledek:** Program vypíše `Chyba, seznam úkolů je prázdný.` a vrátí se do hlavního menu. 
- **Skutečný výsledek:** Program vypsal `Chyba, seznam úkolů je prázdný.` a vrátil se do hlavního menu. 
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-23 – Zadání nečíselné hodnoty při odstraňování úkolu

- **Popis:** Ověření reakce programu při zadání neplatné volby u odstraňování úkolu.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů obsahuje jeden úkol:
  - `1. Nakoupit - Koupit mléko`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `abc`.
  3. Potvrďte stisknutím klávesy Enter.
  4. Zkontrolujte reakci programu.
- **Očekávaný výsledek:** Program vypíše hlášku `Zadejte prosím platné číslo úkolu.` a vrátí se do hlavního menu. 
- **Skutečný výsledek:** Program reagoval správně a zobrazil správnou hlášku `Zadejte prosím platné číslo úkolu.`.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-24 – Zadání negativní hodnoty při odstraňování úkolu

- **Popis:** Ověření reakce programu při zadání negativního čísla u odstraňování úkolu.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů obsahuje jeden úkol:
  - `1. Nakoupit - Koupit mléko`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `-1`.
  3. Potvrďte stisknutím klávesy Enter.
  4. Zkontrolujte reakci programu.
- **Očekávaný výsledek:** Program vypíše hlášku `Úkol s tímto číslem neexistuje.` a vrátí se do hlavního menu. 
- **Skutečný výsledek:** Program reagoval správně a zobrazil správnou hlášku `Úkol s tímto číslem neexistuje.`.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.

## TC-25 – Zadání hodnoty 0 při odstraňování úkolu

- **Popis:** Ověření reakce programu při zadání čisla 0 u odstraňování úkolu.
- **Vstupní podmínky:** Program je spuštěný a seznam úkolů obsahuje jeden úkol:
  - `1. Nakoupit - Koupit mléko`
- **Kroky testu:**
  1. V hlavním menu zvolte `3`.
  2. Na výzvu k zadání čísla úkolu k odstranění zadejte `0`.
  3. Potvrďte stisknutím klávesy Enter.
  4. Zkontrolujte reakci programu.
- **Očekávaný výsledek:** Program vypíše hlášku `Úkol s tímto číslem neexistuje.` a vrátí se do hlavního menu. 
- **Skutečný výsledek:** Program reagoval správně a zobrazil správnou hlášku `Úkol s tímto číslem neexistuje.`.
- **Stav:** Pass
- **Poznámky:** Test ověřuje správnou funkčnost funkce `odstranit_ukol()`.
