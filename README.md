# hankahrabalova.cz – nový web

Statický web (žádný framework, žádné závislosti, nic se neinstaluje). Funguje tak, že se
obsah generuje z `build.py` do složky `public/` – a přesně tu složku `public/` nasazujeme na
Vercel.

## Co kde je

- `build.py` – texty všech stránek a generátor. Tady se upravuje obsah.
- `static/` – vzhled (`styles.css`), drobný JS pro cookie lištu (`script.js`), ikonka a robots.txt.
- `public/` – hotový vygenerovaný web. Tohle je to, co se nahrává/nasazuje. Vzniká automaticky
  spuštěním `build.py`, není potřeba do něj sahat ručně.

## Jak upravit text na webu

1. Otevři `build.py`, najdi příslušnou proměnnou (např. `O_MNE_BODY` pro stránku O mně).
2. Uprav text uvnitř `"""..."""`.
3. Ulož a spusť (potřebuješ mít nainstalovaný Python 3, nic dalšího):
   ```
   python3 build.py
   ```
4. Nahraj změny na GitHub (přes GitHub Desktop) – Vercel automaticky nasadí novou verzi.

## Co ještě potřebuje tvou pozornost

Na webu jsou žluto-oranžová upozornění "Poznámka pro Hanku" přímo v textu stránek – označují
místa, kde jsem něco nechala jako začátek/placeholder a čeká to na tvůj vstup (dopsání článku o
cestě podél hranic, reálný první článek do kategorie Tvoření, fotky, kontaktní formulář napojený
na doručování zpráv, text GDPR stránky). Až to doplníme, poznámky z textu zase odstraníme.

## Struktura webu

- Domů
- O mně
- Konzultace metodou J.I.H.
- Šikulka Hanka (odkaz na e-shop prizealize.cz)
- Blog
  - kategorie Tvoření a háčkování (propojeno s e-shopem)
  - kategorie Cesta a osobní rozvoj (cestování, osobní rozvoj, budoucí "Život je tvoje cesta")
- Kontakt
- Ochrana osobních údajů (GDPR)
