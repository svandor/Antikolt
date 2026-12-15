# 08 — Dizájn alapok (design tokenek)

A „modern megjelenés" nem ízlés kérdése, hanem rendszer: közös tokenek, amelyeket a Qt/QML felület
**és** a kezdőlap (HTML/CSS) ugyanúgy használ. A **szürke (grafit) az alapértelmezett** téma, mert ez a
legkevésbé megerőltető nappal és este is — ezért ez a „kompromisszum nélküli" alap (a felhasználói döntés
szerint).

## 1. Hét felületi téma (négy alap + három antik réz)

| Token | `light` | `grey` (alap) | `dark` | `amoled` |
|---|---|---|---|---|
| `--bg` | `#F7F7F5` | `#2E3134` | `#1C1D1F` | `#000000` |
| `--surface` | `#FFFFFF` | `#35383C` | `#232527` | `#0A0A0A` |
| `--surface-raised` | `#FFFFFF` | `#3C4045` | `#2A2C2F` | `#121212` |
| `--text` | `#1A1A18` | `#EDEDEA` | `#E9E9E7` | `#EDEDED` |
| `--text-muted` | `#5F5F5A` | `#A8AAAD` | `#9A9C9F` | `#9A9A9A` |
| `--border` | `#E1E1DC` | `#44484D` | `#33363A` | `#1E1E1E` |
| `--accent` | `#9A5B2A` | `#D9A06A` | `#D19A63` | `#E3AE78` |
| `--danger` | `#C23B32` | `#FF8A80` | `#F27A72` | `#FF8A80` |
| `--ok` | `#1E7D4F` | `#7BD8A5` | `#6FD3A0` | `#7BD8A5` |

A négy alaptéma accentje a **Régi réz** (`copper`, A) palettát használja. A márkanévhez tartozó három
teljes felület — mind a hét felületi témaként választható, a téma a `ui/theme` beállításban marad meg:

| Token | `copper` — Régi réz | `bronze` — Patinás bronz | `rose` — Vörösréz |
|---|---|---|---|
| `--bg` | `#191512` | `#171A19` | `#1B1313` |
| `--surface` | `#221D18` | `#202423` | `#251B1B` |
| `--surface-raised` | `#2B251F` | `#292E2C` | `#2E2322` |
| `--text` | `#F2E9DF` | `#EFE9E2` | `#F3E9E6` |
| `--text-muted` | `#B8A999` | `#ADA69C` | `#BBA5A0` |
| `--border` | `#463C33` | `#454A47` | `#493B38` |
| `--accent` | `#D9A06A` | `#C49B6B` | `#E0A08C` |
| `--danger` | `#FF8A80` | `#FF8A80` | `#FF8A80` |
| `--ok` | `#7BD8A5` | `#7BD8A5` | `#7BD8A5` |

**Kontraszt-követelmény:** a szövegre WCAG AA (≥ 4,5:1), a nagy szövegre és az ikonokra ≥ 3:1 — ezt
minden témára **automatikusan mérjük** (a CI-ban, egy kontraszt-számító teszttel), nem szemre. A hét téma
accentje a saját hátterén is ≥ 5:1 (mérve: `--themetest`).

Konténer-színek (identitás jelölése, 8 fix szín, minden témában ugyanaz):
`#E0533D`, `#E3A008`, `#2E9E5B`, `#2F6FEB`, `#8E44AD`, `#D6336C`, `#0FA3A3`, `#6B7280`.

## 2. Tipográfia

- Betűtípus: **Inter** (a magyar ő/ű/Ő/Ű karakterek teljes támogatásával) — a kezdőlapon és a Qt felületen
  ugyanaz, hogy a kártya és a felület egy nyelvet beszéljen.
- Méretek: `11` (meta), `13` (alap UI), `15` (kiemelt), `17` (kártyacím), `22` (szakaszcím), `28` (nagy cím).
- Sormagasság: 1,45; betűköz: 0; a címeknél `-0.01em`.
- A magyar szövegekben **kötőjel és gondolatjel** helyes használata (a felületi szövegek i18n-fájlban).

## 3. Térköz, forma, mozgás

| Token | Érték |
|---|---|
| `--space-1..6` | 4, 8, 12, 16, 24, 32 px |
| `--radius-card` | 10 px |
| `--radius-panel` | 14 px |
| `--radius-control` | 8 px |
| `--shadow-1` | `0 1px 2px rgba(0,0,0,.18)` |
| `--shadow-2` | `0 6px 24px rgba(0,0,0,.28)` |
| `--motion-fast` | 120 ms (`ease-out`) |
| `--motion-base` | 250 ms (kártya-morfolás, lásd `02` 4.4.) |
| `--motion-panel` | 200 ms (`cubic-bezier(.2,.8,.2,1)`) |

`prefers-reduced-motion` esetén minden animáció 0 ms-ra vált (és a kártya-morfolás áttűnésre).

## 4. Kártya-méretek és a rács

| Méret | Kártya | Előnézet | Használat |
|---|---|---|---|
| S | 180 × 110 | 164 × 92 | sűrű lista, „gyakran használt" |
| M | 260 × 150 | 240 × 130 | alapértelmezett |
| L | 380 × 220 | 360 × 200 | kiemelt, „folytasd az olvasást" |

Rácsköz: 16 px; a rács **virtualizált** (csak a látható kártyák élnek a DOM-ban — `03` 6. fejezet).
Az előnézet képaránya **16:10**, a kártya alja felé enyhe sötétedő átmenet, hogy a cím mindig olvasható
legyen (a kép tartalmától függetlenül).

## 5. A kártya anatómiája

```
┌─────────────────────────────┐
│  [előnézeti kép 16:10]      │  ← WebP, 260×150
├─────────────────────────────┤
│ ● Cím (max 2 sor, csonkolva)│  ← konténer-szín pont
│ domain.hu            🔒     │  ← 🔒 = bejelentkezve / ⏳ = hamarosan lejár
└─────────────────────────────┘
```

Állapot-jelzések: `🔒` bejelentkezve, `⏳` 24 órán belül lejár, `🔓` kijelentkezve, `📌` kitűzve,
`💤` archivált, `⏳→` törlés folyamatban.

## 6. Vezérlősáv (a lehető legvékonyabb)

Balról: vissza · előre · újratöltés · **⌂ kezdőlap** · cím/kereső mező · konténer-jelvény (szín + név) ·
téma-váltó (világos/szürke/sötét) · széf. Jobbról: memória-jelző (opcionális), menü.
Magasság: 40 px; ikonok 18 px; a címmező kapja a maradék helyet.

**Ahol egy gomb állapotot is jelöl, ott az ikon a felület, a szó a tooltip** (2026-11-18): a hét felületi
témát egy-egy generált ikon képviseli (a téma háttere + szövegszíne), a megnevezés a tooltipben és a
képernyőolvasó-névben van; az oldal-sötétítés holdsarló-ikonja a menüből választható, és a **kitöltése mutatja
az érvényes fokozatot** (üres = kikapcsolva, fekete = sötét, szürke = sötét szürke, meleg = sötét meleg).

## 7. Akadálymentesség

- Teljes billentyűzetes navigáció; fókuszgyűrű minden témában látható (2 px, `--accent`).
- Képernyőolvasó-címkék minden ikonra (`accessibleName`).
- Ne legyen információ kizárólag színben (a konténer-jelzésnél a szín mellé betű is kerül).
- A kártyarács fókuszsorrendje balról jobbra, fentről lefelé; `Home`/`End` a sorok elejére/végére.

## 8. Amit a felület soha nem tesz

- **Nem nyit indokolatlan második ablakot, és nem is tart életben egyet.** Egy böngészőnek egy látható ablaka
  van (a kártya ebbe van ágyazva, nem külön ablak), a motor- és magfolyamatok rejtett csöveken beszélnek, és a
  tálcaikon nem ablak, hanem jelzés. Ha egy indítás mégis plusz ablakot hozna létre (a Windows
  konzol-subsystem programoknak ad egyet), a program **azonnal eldobja** — nem elrejti, nem hagyja ott
  (`DropOwnConsoleWindow`, `main.cpp`). Ez a felhasználói szabály: „szigorúan tilos bármilyen indokolatlan
  plusz ablakot megnyitni és főleg életben tartani" (2026-11-18).
- Nem villog, nem ugrál (a kártya-morfolás a kivétel, de az is 250 ms).
- Nem tesz fel kérdést, amire a válasz megjósolható (pl. „biztosan megnyitod?" — a megnyitás olcsó).
- Nem töm tele feliratot: a kártya címe + domain + állapot elég.
- Nem rejti el a memóriát (a jelző megmutatja, mennyi az éppen használt érték — ez a bizalom része).
- Nem hazudik a témáról: a vezérlősáv választása a **saját** felületeket (ablak, rács) azonnal átfestit, a
  weboldalakat pedig vagy a saját sötét témájuk, vagy a felhasználó által kért „Sötét oldalak" kapcsoló
  (ADR-044) — a `--themetest` mindkettőt méri, pixelenként.

## 9. A sötét oldalak (ADR-044/ADR-045)

A hét felületi téma (`light`/`grey`/`dark`/`amoled`/`copper`/`bronze`/`rose`) a **termék** felülete; egy weboldal világos marad, ha nincs saját sötét
témája. Erre való a vezérlősáv **holdsarló-ikonja** (alapból kikapcsolva, megjegyzett), aminek a menüjében
négy fokozat van:

| Fokozat | Mit tesz a lappal | Mért fényesség (fehér próbaoldal) |
|---|---|---|
| `off` (Kikapcsolva) | semmit | 251 |
| `invert` (Sötét) | invertálás + `hue-rotate(180deg)` | 4 |
| `dim` (Sötét szürke) | ugyanaz + `contrast(0.72)` | 39 |
| `warm` (Sötét meleg) | ugyanaz + `contrast(0.78) sepia(0.35)` | 33 |

A motor egy **nevesített** stíluselemet szúr a lapba, a módváltás lecseréli, a kikapcsolás eltávolítja —
újratöltés nélkül. Nem keverendő az „Oldal-téma: auto/dark/light" gombbal, ami csak *megmondja* a lapnak, mit
szeretne a rendszer.

## 10. Az alkalmazás ikonja és logója

Az ikon a márka jele: **antik réz asztrolábium-embléma**. A kör alakú medál a felhasználó által adott alapból
készül: a kompozíció felső része a réz/bronz szegmensekből álló korong, közepén iránytűvel, alatta a
`ANTIKOLT BÖNGÉSZŐ` szóvédjegy. Az **alkalmazás-ikon** a körkivágott embléma (a sarkai átlátszók, így világos
és sötét panelen is medálként olvasható). A **16 px-es** mérethez a rajz egyszerűsített vektorváltozata
készül (vékonyabb részletek nélkül, nagyobb iránytűvel); **22 px-től a valódi medál** szerepel, a 22–48 px-es
kicsinyítés enyhe élesítést kap, hogy az iránytű a kicsinyítés után is olvasható maradjon. A **logó** a
vízszintes lockup (embléma + szóvédjegy), a Store csempék és a SplashScreen ehhez használják.

- alapkép: `assets/source/antikolt-medallion-base.jpg` (2048×2048; a szóvédjegy és az embléma forrása);
- származtatott források: `assets/antikolt-emblem.png` (körkivágás, 1024×1024), `assets/antikolt-logo.png`
  (vízszintes lockup, 1600×560, átlátszó háttérrel), `assets/antikolt-emblem-small.svg` (16 px);
- generált készletek: `assets/antikolt.ico` (16/20/24/32/40/48/64/128/256, PNG-tömörített keretek),
  `packaging/linux/icons/antikolt-*.png` (16, 22, 24, 28, 32, 36, 40, 48, 56, 64, 72, 96, 128, 192, 256,
  512), a Store-csempék és a SplashScreen a `packaging/msix/assets/` alatt; a Linux-csomag mindegyik
  hicolor PNG-t telepíti (a részletes embléma raszteres, ezért nincs scalable SVG). A natív 22/36/40/56/72/96
  méretek azért kellenek, mert a panel, a tálca és a címsáv ezeken a fizikai méreteken kéri az ikont;
- a **felületi ikonok** (tálca, rendszertálca, címsáv) 22 px-től a részletes medált kapják, nem a 16 px-es
  egyszerűsített vektort: ez utóbbi a 24 px-es cím-/tálcaikonon gyengébb, „másik jelnek” tűnt (S173);
- újragenerálás: `python3 scripts/make-icons.py` (ellenőrzés: `--check`); a script `cairosvg` + Pillow
  csomagot kér, csak fejlesztésidőben;
- a `--selftest` továbbra is `icon=ok`-ot ír; a telepített Linux-héj a hicolor készletből tölti a témajelvényt.
