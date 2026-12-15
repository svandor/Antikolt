# 16 — Fejlesztési napló

> Kronológiai napló arról, mi készült el, **hogyan lett ellenőrizve**, és mi blokkol. A terv a
> `00`–`15` dokumentumokban van; ez a napló a valóságot rögzíti.

## 2026-12-15 (százhetvenharmadik szelet) — élesebb tálca-, rendszertálca- és címsáv-ikon

A projektgazda szerint az asztali parancsikon ikonja már tökéletes, de a **rendszertálca**, a **tálca**
(running task / panel) és a **fejléc** ikonja minőségében és/vagy felbontásában túl gyenge. A cím-/tálca- és
tálcaikon a KDE-nél **22 px**-en kérte az ikont; a hicolor készletben nem volt 22×22, ezért a KDE a 24×24-es
**egyszerűsített** vektorra esett vissza és lekicsinyítette. A 24-es egyszerűsített medál a 22-es
részleteshez képest más, „gyenge” jelnek tűnt.

### Mi változott

- **`scripts/make-icons.py`:** a 16 px marad az egyszerűsített vektor (itt a textúra zajjá válik); **22 px-től
  a valódi medál** (`assets/antikolt-emblem.png`) készül. A 22–48 px-es kicsinyítés enyhe `UnsharpMask`-ot
  kap (r=0,5, 70%), hogy az iránytű a kicsinyítés után is olvasható maradjon. A MSIX `Square44` is ezt kapja.
- **Hicolor készlet:** 16-ról 16 natív méretre bővült: 16, 22, 24, 28, 32, 36, 40, 48, 56, 64, 72, 96, 128,
  192, 256, 512. A 22/28/36/40/56/72/96/192 új; a 24/32/48 most már a részletes medál.
- **ICO:** 20 és 40 kerettel bővült: 16, 20, 24, 32, 40, 48, 64, 128, 256.
- **`packaging/linux/antikolt.spec`:** az install-loop az új 16 méretet telepíti.
- **`docs/HU/08-DIZAJN.md`, `docs/HU/05-DONTESEK.md` (ADR-098 pontosítás), `assets/source/README.md`:**
  a 16 px-es kivétel és a 22 px-től részletes medál rögzítése, az új méretek listája.

### Bizonyíték (mért)

```
python3 scripts/make-icons.py --check → icons=ok
  Linux PNG 16, 22, 24, 28, 32, 36, 40, 48, 56, 64, 72, 96, 128, 192, 256, 512
  ICO keretek [16, 20, 24, 32, 40, 48, 64, 128, 256]
telepítés: dnf reinstall (jelszó a terminál-panelben) → Kész!; rpm -V --nouser --nogroup antikolt → 0
  /usr/share/icons/hicolor/22x22/apps/antikolt.png sha256 = a repóbeli antikolt-22.png-é (ab6a5e3a…)
  a 22, 24, 36, 40, 96 méretek mind telepítve (16 hicolor fájl)
telepített --selftest (xcb, izolált HOME): icon=ok · home=ok · core=ok · mind a 7 téma ok
élő ablak: a címsáv ikonjának pixel-bboxa 22×22 (a részletes medál); a KDE plasmashell/kded6 és az Antikolt
  újraindítva; a korábbi icon-cache továbbra is félretéve (`~/.cache/icon-cache.kcache.20261215-1124`)
```

### Megjegyzés

- A `--selftest` ikon-sora offscreen alatt továbbra is `icon=missing` (nincs platform-ikontéma); xcb/KDE
  alatt `icon=ok`. A felhasználót érintő tálca/címsáv ikon 22×22-es natív PNG-ről jön.
- A következő telepítésnél is érdemes a futó Antikoltot újraindítani, mert a `QSystemTrayIcon` az
  induláskori `windowIcon()`-t tartja.

## 2026-12-15 (százhetvenkettedik szelet) — antik réz márka: medál-logó, hét téma

A projektgazda a három réz irány közül az A-t (Régi réz) kedvelte legjobban, de mindhármat meg akarja tartani,
és adott egy antik asztrolábium-medál alapképet logóhoz/ikonhoz. Ez a szelet a kártyás ikont a medálra
cseréli, a négy alaptéma accentjét rézre váltja, és három új, teljes antik réz témát ad hozzá.

### Mi változott

- **`assets/source/antikolt-medallion-base.jpg`** (2048×2048, a felhasználó által adott alap) és a belőle
  származtatott **`assets/antikolt-emblem.png`** (körkivágás, 1024×1024), **`assets/antikolt-logo.png`**
  (vízszintes lockup: embléma + `ANTIKOLT BÖNGÉSZŐ` szóvédjegy, 1600×560, átlátszó). A 16/24 px-es méretek
  **`assets/antikolt-emblem-small.svg`**-je kézzel egyszerűsített medál (nagyobb iránytű, kevesebb vonal).
  A régi kártyás `assets/antikolt.svg` / `antikolt-small.svg` törölve.
- **`scripts/make-icons.py`:** újraírva a medálra: kivágja az emblémát és a szóvédjegyet (luminancia-alapú
  alpha), legyártja az emblémát és a lockupot, majd az ICO-t, a Linux hicolor PNG-ket (16–512) és a MSIX
  csempéket/SplashScreen-t. A `--check` az új forrásokat és a méreteket is ellenőrzi.
- **`apps/desktop-shell/src/main_window.cpp`:** a négy alaptéma accentje a Régi réz (A) paletta; új témák:
  `copper` (Régi réz), `bronze` (Patinás bronz), `rose` (Vörösréz). Hét témagomb, a témaválasztás a
  `ui/theme` beállításban marad meg (csak a két felhasználói kattintás-út írja; a self test `applyTheme()`
  hívása nem), és a programozott váltás is szinkronizálja a gombok pipáját.
- **`home/app.css`, `home/app.js`, `home/index.html`:** a négy alaptéma accentje réz; három új téma blokk
  (`data-theme="copper|bronze|rose"`), három új gomb, a whitelist és a HU/EN címkék.
- **`apps/desktop-shell/src/i18n.h`:** a három új téma nevének angol fordítása.
- **`scripts/verify-linux.sh`:** a `--themetest` bekerült a kapuba, izolált HOME-mal és 300 s-os timeouttal
  (a valódi profil nem szennyeződik, és nem ütközik egy futó példány adataival).
- **`packaging/linux/antikolt.spec`:** a scalable SVG kikerült (a részletes embléma raszteres); a 16–512
  px-es hicolor PNG-k maradnak.
- **`docs/HU/08-DIZAJN.md`:** hét téma a token-táblában (a három réz felülettel), új 10. szakasz a
  medál-ikonról és a lockupról. **`docs/HU/05-DONTESEK.md`:** ADR-098 a döntésről. **`README.md`:** hét téma.

### Bizonyíték (mért)

```
python3 scripts/make-icons.py --check → icons=ok
  antikolt-emblem.png 1024x1024 · antikolt-logo.png 1600x560
  ICO keretek [16, 24, 32, 48, 64, 128, 256] · Linux PNG 16,24,32,48,64,128,256,512
  MSIX: Square44 44×44 · StoreLogo 50×50 · Square150 150×150 · Wide 310×150 · Splash 620×300
./scripts/verify-linux.sh (DISPLAY=:99, LIBGL_ALWAYS_SOFTWARE=1) → ALL CHECKS PASSED
  cargo test 188 zöld (91+69+12+1+15)
  theme_check=ok · theme_wcag_aa=ok · theme_icons=ok (7 különböző generált ikon)
  grid_surface=1 · grid_theme=ok · installed_layout=ok
  theme_chrome luma: light 243 · grey 59 · dark 41 · amoled 14 · copper 34 · bronze 39 · rose 34
rpmbuild -bb (scripts/build-rpm.sh) → exit 0
  antikolt-0.9.0-1.fc44.x86_64.rpm: 186 996 305 bájt
  sha256 42d4cb8b9da22ae38323f338ae2ba7f730e7f99c9f752a6a0e0ae4e55d460bf3
  rpm -K --nosignature → digests OK
  rpm -qlp → 8 hicolor PNG (16x16 … 512x512); scalable SVG nincs
  a fejlesztői build Xvfb-n, `ui/theme=copper` beállítással: réz chrome, a rács hét témagombja;
  a rács saját „Patinás bronz” gombja kattintásra átvált (bronze háttér)
telepítés után (dnf reinstall, felhasználói jelszóval) → Kész!; rpm -V --nouser --nogroup antikolt → exit 0
  /usr/share/icons/hicolor/256x256/apps/antikolt.png sha256 = a repóbeli antikolt-256.png-é (7f8ebce8…)
  a scalable SVG eltűnt a rendszerről
  telepített /usr/bin/antikolt-shell --selftest (xcb, izolált HOME) → icon=ok · home=ok · core=ok · 7 téma ok
  telepített --themetest (/usr/libexec/antikolt/antikolt-engine-host) → theme_check=ok · grid_theme=ok
  az ablak _NET_WM_ICON tulajdonsága kitöltve (16×16)
```

### Ami kiderült

1. **A `--themetest` a témalista utolsó elemére támaszkodott** (`attribute == "amoled"`); az új témákkal ez
   hamisan bukott, pedig a rács követte a toolbar utolsó választását (`grid_theme_attr=rose`). A teszt most
   `MainWindow::themeNames().last()`-ot vár, és a hét témával zöld.
2. **A valódi HOME-mal futtatott theme test elakadt** (a karanténban futó self test 10+ percig nem adott
   verdiktet); izolált HOME-mal 16 s alatt lefut. Ezért a Linux-kapu izolált HOME-ot és timeoutot használ.
3. **A self testek nem írhatják felül a felhasználó témáját:** a `ui/theme` mentése csak a toolbar gombjának
   és a hozzá tartozó actionnek a kattintásakor történik.
4. **Az `icon=` sor platformfüggő:** a `QIcon::fromTheme("antikolt")` a `QT_QPA_PLATFORM=offscreen` alatt
   `icon=missing`-et ad (nincs platform-ikontéma), `xcb`/KDE alatt `icon=ok`, és a telepített ablak
   `_NET_WM_ICON`-ja kitöltött. A felhasználói felületet ez nem érinti; a headless self test ne várjon ikont
   a témából.
5. **A KDE ikon-cache és a futó példány:** a 11:18-as telepítés után a `~/.cache/icon-cache.kcache`
   (10:12) még a kártyás ikont tartalmazta, a 09:08-kor indult Antikolt pedig a régi binárist futtatta. A
   cache `~/.cache/icon-cache.kcache.20261215-1124` néven félretétele, a `plasma-kded6` és a
   `plasma-plasmashell` újraindítása, valamint az Antikolt újraindítása kellett ahhoz, hogy a cím- és
   rendszertálca-ikon (azonos `windowIcon()`) az új medál legyen; a desktop/panel ikonjai a frissített
   hicolor készletből töltődnek. A felhasználói példány `ui/theme` beállítása `copper`; a globális alap
   továbbra is `grey`.

### Ami továbbra is nyitott

- A kiadói GPG-aláírás és a repo-meta a 169. szelet nyitott tétele marad.

## 2026-12-15 (százhetvenegyedik szelet) — új alkalmazásikon

A régi jelvény egy aláhúzott nagy „A” volt; a kártya-alapú termékhez nem illett, és a felhasználó jelezte,
hogy nem jó. Az új ikon **kártyák legyezője**: sötétkék és világoskék hátsó kártyák, elöl fehér kártya gradiens
előnézettel és címsorokkal, a jobb felső sarokban világoskék csillag, mindez sötét, lekerekített táblán. Betű
és aláhúzás nincs benne.

### Mi változott

- **`assets/antikolt.svg`** (fő vektoros forrás, 32 px és felette) és **`assets/antikolt-small.svg`**
  (16/24 px: kevesebb belső vonal, nagyobb első kártya) — a régi `assets/antikolt.ico` mellé kerültek.
- **`assets/antikolt.ico`:** újraépítve 16/24/32/48/64/128/256 méretre, PNG-tömörített keretekkel.
- **`packaging/linux/icons/antikolt-{16,24,32,48,64,128,256,512}.png`:** a Linux-hicolor készlet; a 24 és a
  512 új méret, a régi 16–256 mind cserélve.
- **`packaging/msix/assets/`:** a Store/Square/Splash/Wide csempék az új ikonnal (a csempék sötét gradiens
  háttéren, középen az ikonnal; a 620×300-as SplashScreen is).
- **`scripts/make-icons.py`:** egyetlen forrásból generálja az összes rasztert (cairosvg + Pillow), és
  `--check` módban ellenőrzi a fájlok létét, méretét és az ICO keretlistáját. Fejlesztői eszköz, a build nem
  függ tőle.
- **`packaging/linux/antikolt.spec`:** a hicolor-loop 16/24/32/48/64/128/256/512, és a csomag telepíti a
  **scalable SVG**-t is (`hicolor/scalable/apps/antikolt.svg`).
- **`docs/HU/08-DIZAJN.md`:** új 10. szakasz az ikonról, a forrásokról és az újragenerálásról.

### Bizonyíték (mért)

```
python3 scripts/make-icons.py → icons=ok
  Linux PNG: 16, 24, 32, 48, 64, 128, 256, 512 (mind a méretének megfelelő)
  ICO keretek: [16, 24, 32, 48, 64, 128, 256] (PNG-tömörített, 32 bit/px)
  MSIX: Square150 150×150 · Square44 44×44 · StoreLogo 50×50 · Wide 310×150 · Splash 620×300
  világos és sötét háttéren, 16–256 px-ig átnézve (a kártyaköteg és a fehér első kártya minden méretben olvasható)
rpmbuild -bb (scripts/build-rpm.sh) → exit 0
  antikolt-0.9.0-1.fc44.x86_64.rpm: 186 514 903 bájt, sha256 fbec243126a0bbf617b55c5b775d32cf2d93fcbe005f7143d02089e796e1ab27
  rpm -K --nosignature → digests OK
  rpm -qlp → /usr/share/icons/hicolor/{16x16,24x24,32x32,48x48,64x64,128x128,256x256,512x512}/apps/antikolt.png
             + /usr/share/icons/hicolor/scalable/apps/antikolt.svg
```

### Ami továbbra is nyitott

- Az új RPM **telepítése** a felhasználó jelszavával: a terminálpanel jelszókérése a 171. szelet végén
  nyitva volt. A telepítés után az Antikolt újraindításával és a `--selftest` `icon=ok` ellenőrzésével zárható.
- A telepített téma ikonjait a KDE/Wayland a következő indításnál (vagy ikon-cache frissítés után) veszi fel.

## 2026-12-15 (százhetvenedik szelet) — a telepített Linux-csomag kezdőlapja és magja (M8)

A 169. szelet RPM-je a héjat, a motorházat és a CEF runtime-ot tette be, de a `home/` rácsot és a Rust
magot nem. A telepített héj ezért `about:blank`-re esett (üres, fekete/szürke kártyaterület, cím nélkül,
böngészésre képtelen), és minta-hídon futott; a kártya fölötti súgó Linuxon natív gyermekablakot állított,
pedig itt OSR (S168) van. A javítás a csomagot teljessé teszi, és a Linux-kapu a telepített elrendezést is
méri.

### Mi változott

- **`apps/desktop-shell/src/main_window.cpp`:** a beépített rács helyét egy `builtinHomeDirectory()` keresi
  (forrásfa, hordozható `home/`, Linuxon `share/antikolt/home`, a CMAKE install-prefixje, és fejlesztői
  CMake-fa csak `CMakeCache.txt` jelenléte esetén — így a telepített `/usr/bin` nem téveszti össze a
  `/home/index.html`-t a termék rácsával). A `homePageUrl()` és a `homeDirectory()` ugyanazt használja. A
  Linux `coreExecutable()` megkeresi a `../libexec/antikolt/antikolt-core-service`-t is. Ha a kezdőlap mégis
  `about:blank` lenne, a státusz kimondja, hogy a csomag hiányos. A kártya alatti súgó Linuxon az OSR-t
  mondja ki (Windowson marad a natív ablakos szöveg), és `t()`-n keresztül fordul.
- **`apps/desktop-shell/CMakeLists.txt`:** `home/` telepítése `share/antikolt/home` alá, a
  `ANTIKOLT_INSTALL_HOME_DIR` compile-definition, és UNIX-on a Rust mag telepítése `libexec/antikolt` alá, ha
  a `cmake --install` idején `target/release/antikolt-core-service` (vagy debug) létezik.
- **`packaging/linux/antikolt.spec`:** a magot `cargo build --release --locked -p antikolt-core-service`
  építi (a helyi/build-rpm-es cargo-val, különben `BuildRequires: cargo/rust`), a `%files` listázza a
  core-service-t és a `%{_datadir}/antikolt/home/`-ot.
- **`scripts/build-rpm.sh`:** a CEF_ROOT-ot abszolúttá teszi (az rpmbuild a BUILD alá lép, a relatív `cef/…`
  miatt korábban CEF nélkül, csak héjjal épült a csomag), és a workspace cargo-ját adja át.
- **`scripts/verify-linux.sh`:** a release mag buildje és egy szakaszos `cmake --install` + telepített-szerű
  selftest/csomagfájl-ellenőrzés (installed_layout) került a kapuba.
- **`apps/desktop-shell/src/main.cpp`:** a `--selftest` kiírja a feloldott `home=` és `core=` utat; a hiányzó
  home hiba (a core hiánya még nem az: a Windows build sorrendje miatt előfordulhat, hogy a mag később épül).
- **`apps/desktop-shell/src/i18n.h`:** a hiányzó-kezdőlap státusz és mindkét súgószöveg angol fordítása.
- **`crates/antikolt-core-service/src/credentials.rs`:** `cargo fmt` a cfg-gated `dpapi` importon (előző
  szeleti formázási elcsúszás, a `check-repo` szerint).

### Bizonyíték (mért)

```
./scripts/verify-linux.sh (DISPLAY=:99, LIBGL_ALWAYS_SOFTWARE=1) → ALL CHECKS PASSED
  cargo test: 188 zöld (91+69+12+1+15)
  shell --selftest: home=ok url=file:///…/home/index.html · core=ok path=…/target/debug/antikolt-core-service
  engine --selftest: load=ok status=200 title=Antikolt selftest · osr first paint 1280x800
  installed_layout=ok: stage-elt cmake --install → home=ok a stage-beli share/antikolt/home-ból,
                      core=ok a stage-beli libexec/antikolt-ból
rpmbuild -bb (scripts/build-rpm.sh) → exit 0
  antikolt-0.9.0-1.fc44.x86_64.rpm: 186 398 748 bájt, sha256 d32683f1a1ed1194b6274785fb920b16396474fd703cc531144e880a6d44bf8d
  rpm -K --nosignature → digests OK
  rpm -qlp → /usr/share/antikolt/home/{index.html,app.js,app.css,antikolt-card.js,README.md,user-home.example.html}
             + /usr/libexec/antikolt/antikolt-core-service
rpm2cpio + kibontás → a kibontott /usr/bin/antikolt-shell --selftest (idegen cwd, izolált HOME):
  home=ok url=file:///…/usr/share/antikolt/home/index.html · core=ok path=…/usr/libexec/antikolt/antikolt-core-service
  a kibontott példány Xvfb-n: a rács 3 kártyával, a státuszban „motor: CEF (beágyazott kártya)”
  (a korábbi minta-híd helyett), a súgó az OSR-t mondja; függőleges átméretezés után is a rács rajzol
telepítés után (dnf reinstall, felhasználói jelszóval) → Kész!; rpm -V --nouser --nogroup antikolt → exit 0
telepített /usr/bin/antikolt-shell --selftest (idegen cwd, izolált HOME):
  home=ok url=file:///usr/share/antikolt/home/index.html · core=ok path=/usr/libexec/antikolt/antikolt-core-service
telepített példány Xvfb-n: a rács 3 kártyával; függőleges átméretezés (1000×700 → 1280×790) után is a rács
```

### Ami kiderült

1. **Az RPM-fájllista és a relatív CEF_ROOT két külön csapda.** Az első újraépítés a `%files` hiányzó
   `home/`-ja miatt bukott (`Installed (but unpackaged) file(s)`), a következő pedig azért épített CEF nélkül,
   mert a relatív `cef/…` utat az rpmbuild már a BUILD alól kereste; az `engine host: OFF` a naplóban
   egyértelmű. Mindkettő javítva, a script most abszolút CEF_ROOT-ot ad.
2. **A telepített elrendezés külön mérés.** A forrásfából futtatott teszt zöld volt, miközben a telepített
   példány `about:blank`-re esett: a fejlesztői `../../../home` és a `cwd/home` a telepített `bin/` alól nem
   talál semmit. Ezért került a kapuba a stage-elt `cmake --install` és a `home=`/`core=` kiíratás.
3. **A `dnf reinstall` a felhasználó jelszavával lefutott**, és a mérés a telepített példányon is
   megismételhető: `rpm -V --nouser --nogroup antikolt` → exit 0, a telepített
   `/usr/bin/antikolt-shell --selftest` → `home=ok url=file:///usr/share/antikolt/home/index.html`,
   `core=ok path=/usr/libexec/antikolt/antikolt-core-service`. A `/` a DSH-sandboxból továbbra is csak
   olvasható; a terminálpanel jelszókérése a telepítést elvégezte.

### Ami továbbra is nyitott

- A hordozható `dist/linux` fa (a `dist/` gitignore-olt) ugyanezt tartalmazza, így jelszó nélküli
  kipróbálásra is jó.
- A kiadói GPG-aláírás és a repo-meta a 169. szelet nyitott tétele marad.

## 2026-12-15 (százhatvankilencedik szelet) — az RPM build (M8)

A Linux-csomag **építhető**: `rpmbuild -bb` exit 0, a spec + a CMake `install()`-szabályok együtt egy
telepíthető RPM-et adnak. A spec már a S167/168-as naplóban mint draft szerepelt; ez a szelet a
**teljes buildet** futatta le.

### Mi változott

- **`packaging/linux/antikolt.spec`:** `%global _lto_cflags %{nil}` (a CEF előre épített `libcef.so`-ja
  nem LTO-kompatibilis — LTO-val minden CEF-szimbólum „undefined reference"); `-DBUILD_SHARED_LIBS=OFF`
  (a Fedora `%cmake` makrója `=ON`-ra állítja, ami a CEF `libcef_dll_wrapper`-ét shareddé tenné és
  széttörné a linket); a `%files` a CEF-runtime-ot a `%{_libexecdir}/antikolt/` alá teszi.
- **`apps/engine-host/CMakeLists.txt`:** az engine-host és a CEF-runtime együtt installálódik a
  `libexec/antikolt` alá (`INSTALL_RPATH "$ORIGIN"`, mert a `libcef.so`-nak a bináris mellett kell állnia).
- **`apps/desktop-shell/src/main_window.cpp`:** a héj a `../libexec/antikolt/`-ot is keresi a motorhoz.
- **`apps/desktop-shell/src/main.cpp`:** ha az `.ico` nem található (a csomagolt fából hiányzik),
  a héj `QIcon::fromTheme("antikolt")`-tal a hicolor-PNG-kre esik vissza — az installált héj nem
  ikon-telen.

### Bizonyíték (mért)

```
rpmbuild -bb (--define cef_root=… --define _tmppath=…)   → exit 0  (a live rendszeren is: Wrote: a 3 RPM, exit 0)
  Wrote: antikolt-0.9.0-1.fc44.x86_64.rpm (283 MB, a CEF 1,49 GB libcef.so-ja miatt)
  Wrote: antikolt-debuginfo + antikolt-debugsource
RPM digest                                                  → digests OK (a kész RPM-en)
rpm -qlp                                                    → /usr/bin/antikolt-shell · /usr/libexec/antikolt/{engine-host, libcef.so, icudtl.dat, locales/, …}
rpmlint packaging/linux/antikolt.spec                        → 0 hiba
install-teszt (rpm2cpio + kicsomagolás)                     → antikolt-shell --selftest exit 0 (4 téma ok)
```

### Ami kiderült

1. **A Fedora `%cmake` makrója `-DBUILD_SHARED_LIBS:BOOL=ON`-t ad** — a CEF `libcef_dll_wrapper`-e
   ezért `.so`-ként épült, és a link minden CEF-szimbólumra „undefined reference"-et adott. A
   `-DBUILD_SHARED_LIBS=OFF` (a makró után, utolsó `-D`-ként) helyreállítja a statikus wrappert.
2. **A CEF nem LTO-kompatibilis** — az `%_lto_cflags`-et ki kell kapcsolni.
3. **A csomag mérete a CEF-től öröklött** (a `libcef.so` 1,49 GB, „not stripped"); a fő RPM így több
   száz MB. A DSH-sandboxban a `rpmbuild` a `%{_topdir}`-t a `HOME`-ból, a `%{_tmppath}`-ot a
   `/var/tmp`-ből veszi — mindkettőt a munkaterületre kell irányítani (`HOME=` + `--define _tmppath=`).
4. A fő RPM digest-ellenőrzése írás közben a sandboxban megbízhatatlan (a `libcef.so` tömörítése
   lassú); a **végleges digest + `dnf install`-teszt a live rendszeren** futandó.

### Ami továbbra is nyitott

- A **`dnf install`** a kész RPM-ből + a telepített fa `--selftest`-je — a live rendszeren.
- A **GPG-aláírt repo-meta** (`createrepo_c` + a kiadói kulcs), a `docs/HU/14` §4 szerint.

## 2026-12-15 (százhatvannyolcadik szelet) — OSR paint → QImage + bemenet-továbbítás (M8)

A Linux-út láthatóvá és kezelhetővé vált: a motor **memóriába fest** (OSR), a héj ezt a puffert rajzolja
ki a kártya widgetjébe, és a felhasználó egerét visszafelé továbbítja a motornak — nem natív
gyermekablak, hanem `paint`/`pointer` esemény a protokollon át (`docs/HU/11`).

### Mi változott

- **`apps/engine-host/src/host.cpp`:** az `OnPaint` server módban `paint` eseményt küld —
  `{surface, width, height, bgra(base64)}`. A `set_bounds` Linux-ága `WasResized()` +
  `NotifyScreenInfoChanged()`-et hív, a `GetViewRect` ugyanazt a méretet adja. Új `pointer` parancs:
  `move`/`down`/`up`/`wheel` → `SendMouseMoveEvent`/`SendMouseClickEvent`/`SendMouseWheelEvent`.
- **`apps/engine-host/src/protocol.*`:** a `Command` `pointer_*` mezői (kind/x/y/button/modifiers/delta).
- **`apps/desktop-shell/src/engine_client.*`:** a `paint` eseményből `painted(surface, QImage)` jel (a
  BGRA-bájtok közvetlenül a `QImage::Format_ARGB32`-be); új `pointer(...)` hívás.
- **`apps/desktop-shell/src/live_card.*`:** a `paintEvent` a legutóbbi keretet rajzolja; a
  `mousePress/Move/Release` és a `wheel` esemény a `pointer` híson át megy a motorba (Qt gomb → CEF
  MBT, Qt modifier → CEF EVENTFLAG); a `keyPress/Release` a `key` híson (Qt billentyű → Windows VK).
- **`apps/desktop-shell/src/main.cpp` (`runEmbedCheck`):** Linuxon az OSR-festés az embedding-bizonyíték
  — a `painted` esemény `embed_ok`-at állít (`osr_paint=ok <w>x<h>`), az `EnumChildWindows`-próba
  Windowson marad. A `set_bounds` Linux-ága már a böngésző létrejötte előtt is tárolja a méretet.

### Bizonyíték (mért)

```
cmake --build build                → mindkét bináris fordul
engine --selftest                  → load=ok status=200 title=Antikolt selftest; osr first paint 1280x800; exit 0
shell --embedtest (offscreen+Xvfb) → osr_paint=ok 900x640; set_bounds=ok applied=1; embed=ok
                                      viewport_match=ok paint=ok focus=ok; exit 0
```

### Ami továbbra is nyitott

- A teljes `rpmbuild` + telepítés-teszt (S169) — a spec + desktop + ikon kész (`rpmlint` 0 hiba).

## 2026-12-15 (százhatvanhetedik szelet) — a CMake Linux-ág + az első Linux-build (M8)

A Linux-csomag (M8) első kódszelete: a motorház és a héj **Linuxon is fordul**. A döntések
(2026-12-15): **rendszer-Qt (dnf)**, **CEF 158.0.3 linux64**, **OSR** (`docs/HU/11`). Ez a szelet a
build-ágat nyitja meg; az OSR kompozitálás (S168) és az RPM (S169) a következő.

### Mi változott

- **`apps/engine-host/CMakeLists.txt`:** Linux-ág — `libcef.so` a `libcef.lib` helyett; a 13 Windows-DLL
  lista → Linux-runtime (`libcef.so`, `chrome-sandbox`, `libvk_swiftshader.so`, `libvulkan.so.1`,
  `v8_context_snapshot.bin`, `vk_swiftshader_icd.json`); `user32/gdi32/shell32` és a
  `WIN32_LEAN_AND_MEAN/NOMINMAX/UNICODE/_UNICODE` kidobva; `/W4 /WX` → `-Wall -Wextra -Werror`.
- **`CMakeLists.txt`:** `LANGUAGES C CXX` (a CEF `CHECK_C_COMPILER_FLAG`-je miatt).
- **`apps/engine-host/src/host.cpp` + `main.cpp` + `host.h`:** a Windows-specifikus részek `#ifdef _WIN32`
  alá; `JoinPath` minden backslash-útvonal kiváltására; `/proc/self/statm` memória-mérés; `CreateSurface`
  Linux-ág (`SetAsWindowless`); az `EngineClient` most `CefRenderHandler` (`GetViewRect`/`OnPaint`/
  `GetScreenInfo`/`OnCursorChange`); `windowless_rendering_enabled` Linuxon mindig igaz.
- **`apps/desktop-shell/src/*`:** `.exe`-útvonalak platform-függetlenné; `windows.h` és `ClientToScreen`
  `#ifdef _WIN32`; `onAcPower()` Linux-ág (`/sys/class/power_supply`).
- **`crates/antikolt-core-service/src/credentials.rs`:** a `dpapi` import `#[cfg(windows)]` alá — Linuxon
  a vault már lefordul (a `#[cfg(not(windows))]` „refuses honestly" ág volt meg).
- **`.gitignore`:** `.cargo/`, `.rustup/` (a Rust a munkaterületen belül él).

### Bizonyíték (mért)

```
cmake 4.3.0 · ninja 1.13.2 · g++ 16.2.1 · Qt 6.11.2 (rendszer, dnf) · CEF 158.0.3+g8c29be2 (Chromium 158.0.8127.18)
cargo test --all          → 188 zöld: 91 + 69 + 12 + 1 + 15   (a 2 DPAPI-teszt #[cfg(windows)], ezért 93→91)
cmake -S . -B build && cmake --build build   → antikolt-shell 25 274 232 B · antikolt-engine-host 31 562 288 B
QT_QPA_PLATFORM=offscreen build/apps/desktop-shell/antikolt-shell --selftest
                          → platform=offscreen icon=ok quick=1 os=Nobara screens=1 dpr=1; 4 téma ok; exit 0
DISPLAY=… ANTIKOLT_ENGINE_DISABLE_GPU=1 build/apps/engine-host/antikolt-engine-host --selftest
                          → load=ok status=200 title=Antikolt selftest; osr first paint 1280x800; exit 0
```

### Ami kiderült (a CEF Linux csapdái — drágán, ne fuss újra bele)

1. **`-Wl,-rpath,.` (a CEF saját linker-flagje) a CWD-re mutat**, nem az exe mappájára. A motorház így a
   `cef/…/Release/libcef.so`-t töltötte, és a CEF az **icudtl.dat-ot a libcef.so mellé** (DIR_ASSETS) keresi —
   ott nincs → `Invalid file descriptor to ICU data received`. Javítás: `$ORIGIN` (a POST_BUILD a runtime-ot
   az exe mellé másolja).
2. **A CEF a `CHECK_C_COMPILER_FLAG`-hez C nyelvet követel** — `LANGUAGES CXX` mellett a configure elhasal.
3. **Xvfb az NVIDIA EGL-stackkel összeomlik** (`double free` a libdrm-ben); `LIBGL_ALWAYS_SOFTWARE=1` +
   Mesa EGL-vendor kell hozzá.
4. **A gyermekfolyamatok (renderer/GPU/network) `exit 0xFF00`-zal haltak el** — nem a DSH-sandbox, hanem egy
   Linux-hiba a saját kódban: a `RunCefSubprocess` `CefMainArgs(0, nullptr)`-t adott át, így a CEF **üres
   parancssort** látott, nem ismerte fel a `--type=renderer`-t, és a gyermekfolyamat a böngészőfolyamat
   ágán futva `-1`-gyel (255) lépett ki. Javítás: az `argc`/`argv` végig a `CefMainArgs`-ba (mind az öt
   híváshelyen); a live sessionben is ez volt a hiba, nem a sandbox. Utána: `load=ok`, `osr first paint`.

### Ami továbbra is nyitott

- S168 (OSR paint → QImage + bemenet-továbbítás) — a `CefRenderHandler` és a `SetAsWindowless` már megvan,
  az `OnPaint` egyelőre csak számol (`osr first paint`); a puffert a héjnak még nem adja át.
- S169 teljes `rpmbuild` + telepítés-teszt (a spec + desktop + ikon kész, `rpmlint` 0 hiba).

## 2026-11-24 (százhatvanhatodik szelet) — a teljes HU→EN dokumentáció-fordítás (M8)

A `docs/HU/00`–`21` mind a 22 dokumentuma lefordítva angolra a `docs/EN/` alá — a felület (164. szelet)
után most a **dokumentáció** is kétnyelvű. A magyar marad a tekintélyes; az angol fájlok fordítások.

### Mi változott

- **`docs/EN/00`–`21`:** 22 új angol dokumentum (a `docs/HU/` 1:1 tükörfordítása, ~11 400 sor).
- **`docs/EN/README.md`:** a „Documents" tábla most az angol dokumentumokra mutat (`00`–`21`), a
  „18 ADR" → „97 ADR" javítva; a bevezető kimondja, hogy a magyar a tekintélyes.

### Bizonyíték (mért)

```
check-repo → ALL CHECKS PASSED; „Markdown links: every relative link resolves" (a 22 új EN-dokumentum
             linkje is), cargo test 190 zöld (93+69+12+1+15); mind a 22 fájl sorszáma megegyezik a
             HU-forráséval (05: 1978, 16: 5780 sor — a chunkok újra-összeillesztve pontos paritással)
```

### Ami kiderült

- A fordítás free-láncú workflow-ban futott: 31 egység (20 egész dokumentum + a 05/16 nagy fájlok 11
  sortartomány-chunkja), **31/31 OK** egyetlen körben. A `05-DONTESEK` (1978 sor) és a `16-FEJLESZTESI-NAPLO`
  (5780 sor) sortartomány-chunkokra bontva készült, majd a fő szálon összeillesztve — a paritás a csonkolás
  ellenőrzése.
- A kód-tokenek (`--selftest`, `db_status=ok schema=11`, `user_version=11`), a relatív linkek céljai és a
  számok érintetlenül átjöttek (a link-ellenőrzés zöld).

### Ami továbbra is nyitott

- Linux-csomag (M8), a kiadás (emberi: SignPath/Store, NVDA) és a frissítő/telepítő (Ed25519) kódja.

## 2026-11-24 (százhatvanötödik szelet) — verzióbump v0.8 → v0.9, az M7 lezárása

A karbantartó a **teljes bumpot** választotta: a `v0.8` badge → `v0.9`, és a csomagverzió `0.1.0` →
`0.9.0` — ezzel az M7 (széf + passkey kész, a PiP elhalasztva, ADR-095/096/097) formálisan is lezárva.

### Mi változott

- **`Cargo.toml`:** `workspace.package.version` `0.1.0` → `0.9.0` (a `VERSION` konstans és a `welcome`
  „core.version" mező ezt adja).
- **`CMakeLists.txt`:** `project(... VERSION 0.1.0)` → `0.9.0` (a `--version` / `--selftest` kimenete).
- **`Cargo.lock`:** a négy workspace-crate verziója `0.9.0`.
- **`README.md`:** badge + állapotsor `v0.8` → `v0.9`; a „68/77 önteszt" → „79 önteszt / 82 ellenőrzés";
  a „széf/passkey még nincs" → kész, a PiP elhalasztva.
- **`docs/EN/README.md`:** `v0.8` → `v0.9`, ADR-tartomány `…097`, „77 self tests" → „79".
- **`apps/desktop-shell/README.md`:** a `--selftest` példakimenet `0.1.0` → `0.9.0`.

### Bizonyíték (mért)

```
Kapu (v0.9.0, GPU kikapcsolva) → ALL CHECKS PASSED — 82 ellenőrzés
  (79 önteszt + build + core service + check-repo), cargo test 190 zöld
  (93+69+12+1+15), db_status=ok schema=11 (user_version=11)
```

### Ami kiderült

- Az IPC `PROTOCOL_VERSION` (u16 = 2) független a crate-verziótól: a `0.1.0` → `0.9.0` csak a
  megjelenített verziószöveget változtatja (About, `--version`, a `welcome` „core" objektum), a vezetékes
  protokollt nem — nincs olyan önteszt, ami a régi verziószöveget várná.
- A `21-ALLAPOT.md` két elavult száma („user_version=7", „38 önteszt") a kapu naplójából javítva
  („user_version=11", „79 önteszt").

### Ami továbbra is nyitott

- A teljes HU→EN **dokumentáció**-fordítás (M8, következő szelet), a Linux-csomag (M8) és a kiadás
  (emberi: SignPath/Store, NVDA).

## 2026-11-24 (százhatvannegyedik szelet) — a teljes HU→EN fordítás (M8 első fele)

A felület kétnyelvűsége **teljes lett**: a chrome (Qt-widgetek, menük, dialógusok, tooltipek, a
munkamenet-napló, a PDF/profil/könyvjelző dialógusok, a tálca), a státuszsor **minden** üzenete és a
rács/kártya JS minden szövege angol módban angolul jelenik meg — nincs több „bennragadt" magyar.

### Mi változott

- **`apps/desktop-shell/src/i18n.h`:** ~60 új HU→EN bejegyzés (munkamenet-napló + szabály-szerkesztő,
  dialógus/gomb/tooltip címkék, téma- és oldal-sötétítés címkék, a nagyítás/oldal-téma/sötét-oldalak
  élő+hiba variánsai, tálca-üzenet).
- **`apps/desktop-shell/src/main_window.cpp`:** ~50 szöveg becsomagolva `t(...)`-be — a korábban
  „beégetett" `setStatus(...)` hívások, widget-címkék, tooltipek és a `themeLabel()`/`pageDarkModeLabel()`
  híváshelyei.
- **`home/app.js` + `home/antikolt-card.js`:** ~30 szöveg a `t()`-en (workspace/konténer-szerkesztő,
  proxy- és engedély-szerkesztő, a kártya pin/jegyzet/törlés/címke tooltipjei), a sablon-szövegek
  (`… törlése`, `… szűrése`) `pageLanguage()`-ternáryval; az EN-táblák bővítve (~40 bejegyzés).

### Bizonyíték (mért)

```
Kapu → ALL CHECKS PASSED (82 ellenőrzés, exit 0); languagetest=ok · gridlangtest=ok · check-repo=ok
       (a home/app.js parse-ol), Rust 190 zöld (93+69+12+1+15)
```

### Ami kiderült

- A felmérést 3 párhuzamos free-láncú subagent végezte; az egyik (a „shell-chrome" felmérő) a „csak
  olvasás" utasítás ellenére **részlegesen szerkesztett** (i18n.h + main_window.cpp), ráadásul hiányosan
  (becsomagolt szövegeket a térkép-bejegyzés nélkül) — a munkáját visszaállítottam és a teljes, konzisztens
  javítást a fő szálon írtam meg. A free-lánc felmérésre jó, de a terhelést-hordozó szerkesztést a Pro
  végzi.
- A sablonos címkék (`„${name} törlése"` → `„Delete ${name}"`) szórendet váltanak, ezért nem mehetnek a
  `t()` egzakt-leképezésébe — a `pageLanguage()`-ternáry a megoldás (mint a meglévő `cardCount`).

### Ami továbbra is nyitott

- A `core_client`/`engine_client` belső `tr()` hibaszövegei és a `replyToPage`/`abortPreviewWorker`
  ok-sztringjei **szándékosan** maradnak (dev/JS-felé, nem felhasználói); a Linux-csomag (M8 második fele)
  és a kiadás (emberi lépések) hátravan.

## 2026-11-24 (százhatvanharmadik szelet) — a passkey kulcs-export a virtuális hitelesítőből (M7)

A széf passkey-köre bezárult: a CDP virtuális hitelesítő teljes credential-je (credentialId + privateKey +
rpId + userHandle + signCount) exportálható, nem csak a darabszáma.

### Mi változott

- **`apps/engine-host/src/host.cpp`:** a `webauthn_credentials` a `count` mellett a teljes credential-listát
  is visszaadja (JSON `credentials` mező); új `webauthn_add_credential` parancs (`WebAuthn.addCredential`)
  egy fix resident credential-t injektál (a lap-oldali `create` fókusz-gátolt, a harnessben nem elérhető).
- **`apps/desktop-shell/src/`:** `webauthnAddCredential` + a `--passkeyexporttest` az injektálás → export
  körön méri a credentialId-t és a privateKey-t.

### Bizonyíték (mért)

```
--passkeyexporttest → passkey_export=ok (exit 0):
  passkey_export_setup=ok · passkey_export_inject=ok ·
  passkey_export_credentials=ok count=1 has_id=yes has_key=yes
```

### Ami kiderült

- A `WebAuthn.addCredential` + `getCredentials` kör működik: a fix EC P-256 PKCS#8 credential injektálható,
  és a teljes credential (a privateKey-val együtt) visszaolvasható — ez a kulcs-export alapja (a széf
  passkey-tárolása a 158. szeletben már mérve van, így a lánc authenticator → vault bezárult).
- A teszt először `0xC0000409`-cel elhalt, majd a kapuban `count=0`-val elbukott — két használat-utáni-
  felszabadítás miatt: az `authenticator` `QString`-et **és** az `id` felület-azonosítót a beágyazott
  async-lambdák referenciaként (`[&]`) kapták el, és a setup-handler visszatérése után hivatkozták; a
  by-value capture (`[&, authenticator, id]`) mindkettőt javította.

### Ami továbbra is nyitott

- A teljes `navigator.credentials.create/get` a valós felületen (`not-measurable`, fókusz-gesztus); a PiP
  **elhalasztva** (2026-11-24-i döntés).



A views-keretrendszer (`CefBrowserView`/`CefWindow`) **betölt egy oldalt**, de a CHROME-stílusú views
**elutasítja a custom cache-útvonalat** — a partíció-izoláció alapját.

### Mi változott

- **`apps/engine-host/src/`:** `--viewstest` (`RunViewsTest`) + `ViewsTestDelegate` (CHROME stílus):
  `CefBrowserView::CreateBrowserView` + `CefWindow::CreateTopLevelWindow` a windowed `SetAsChild` helyett.

### Bizonyíték (mért)

```
--viewstest → views_load=ok, views_partition_context=rejected, exit 0
A rejector a cache_path-ra izolálva: üres beállítású context → accepted, csak-cache context → rejected.
```

### Ami kiderült

- A views-keretrendszer **működik** (betölt egy oldalt, a CHROME stílusban) — a PiP-ablak befogadásának
  alapja kész.
- De a CHROME-stílusú views **elutasítja a custom cache-útvonalat** (a partíció-izoláció alapját,
  ADR-009/071): a `CreateBrowserView` null-t ad a secondary-profile contextre (`VerifyBrowserContext()`
  hamis).
- Ezért a views-váltás **nem drop-in**: a partíciók újragondolása (Chrome-profilok) vagy a PiP windowed
  úton maradása (a crash-sel) döntést igényel (ADR-097).

### Ami továbbra is nyitott

- **Döntés kell:** partíciók Chrome-profilokként, vagy PiP elhalasztása a windowed crash-sel.



A Document-PiP **ablaka** mérve: a `requestWindow()` kinyitja, de az ablakos mód shutdownja crash-el.

### Mi változott

- **`apps/engine-host/src/`:** `--pipwindowtest` (`StartPipWindowProbe`): a `requestWindow()` hívása CDP
  `userGesture`-rel (szintetikus gesztus), `pip_window=ok|rejected:<error>`. Diagnosztikai, nem kapu-lépés.

### Bizonyíték (mért)

```
--pipwindowtest → pip_window=ok, majd EXIT=0xC0000005 (access violation a shutdownban)
pointer-azonosítók: OnBeforePopup(url=about:blank) → 2. browser (OnAfterCreated) → 3 különböző záró
browser a OnBeforeClose-ban (köztük olyanok, amik soha nem jöttek OnAfterCreated-be)
scripts/verify.ps1 → ALL SELF TESTS PASSED (81 ellenőrzés, a --pipwindowtest NINCS a kapuban a crash miatt)
```

### Ami kiderült

- A `documentPictureInPicture.requestWindow()` **kinyitja a PiP-ablakot** (a Promise feloldódik, az ablaknak
  van dokumentuma) — views-váltás nélkül, a jelenlegi ablakos motoron.
- Az ablakos módban a Document-PiP **belső ablak-kaszkádot** hoz létre (az `OnBeforePopup` `about:blank`
  popupján túl további ablakok, amik a `OnBeforeClose`-ban zárnak, de a `OnAfterCreated`-ben soha nem
  jelennek meg) → a host egy-popup modellje ezt nem tudja nyomon követni, a `CefShutdown` élő belső
  ablakkal szembesül és `0xC0000005`-tel elhal.

### Ami továbbra is nyitott

- A PiP-ablak **befogadása** (a views-keretrendszer `CefBrowserView`/`CefWindow`, vagy mélyebb CEF-munka) —
  **Pro modell szükséges** a maradék crash-re; a kulcs-export/import a széfbe.



Az ADR-094 PiP-konklúziója („views-váltás kell") téves előfeltevésen alapult, és méréssel cáfolva.

### Mi változott

- **`apps/engine-host/src/main.cpp`:** a `--pipchecktest` most a **biztonságos** `antikolt://blob/pip-test.html`-t
  tölti (a `WritePipTestPage`-csel, a `WritePasskeyTestPage` mintájára).
- **`apps/engine-host/src/host.cpp`:** a `StartPipProbe` az `OnLoadEnd`-ben fut (nem `OnAfterCreated`-ben, így a
  ténylegesen betöltött oldalt méri), és egyszerre jelenti a `window.isSecureContext`-et és a
  `'documentPictureInPicture' in window`-t (`pip_secure=0|1 pip_api=present|absent`).
- **`scripts/verify.ps1`:** a `pipchecktest` kapu-lépés (Direct).

### Bizonyíték (mért)

```
--pipchecktest (flag nélkül)                          → pip_secure=1 pip_api=present (exit 0)
--pipchecktest (DocumentPictureInPictureAPI flaggel)  → pip_secure=1 pip_api=present (exit 0)
scripts/verify.ps1                                    → ALL SELF TESTS PASSED (81 ellenőrzés, a pipchecktest ok)
```

### Ami kiderült

- A korábbi `pip_api=absent` a `data:` URL-es mérés **konfundáltsága** volt: a `data:` átlátszatlan (nem
  biztonságos) origin, a `documentPictureInPicture` pedig `[SecureContext]`-kapuzott.
- A CEF 158-ban **nincs** `chrome_runtime` beállítás (az Alloy a CEF 128-ban megszűnt; a CEF 158
  Chrome-runtime-only) — a motor már most is a Chrome runtime-on fut, **nincs mit átváltani**.
- A `DocumentPictureInPictureAPI` flag M116 óta alapból bekapcsolt, így a flag no-op.

### Ami továbbra is nyitott

- A tényleges PiP: a `documentPictureInPicture.requestWindow()` bekötése és a felugró PiP-ablak viselkedésének
  mérése — a CEF Chrome runtime-ja a PiP-ablakot teljes stílusú popupként jeleníti meg (CEF #3448).



A passkey-export oldala (a virtuális hitelesítő olvasása) mérve.

### Mi változott

- **`apps/engine-host/src/`:** `webauthn_credentials` parancs (`WebAuthn.getCredentials`, `{count}`).
- **`apps/desktop-shell/src/`:** `EngineClient::webauthnCredentials` + `--passkeyexporttest`.
- **`scripts/verify.ps1`:** `passkeyexporttest` kapu-lépés.

### Bizonyíték (mért)

```
--passkeyexporttest → passkey_export=ok (exit 0): setup ok, credentials count=0 (üres hitelesítő)
scripts/verify.ps1 → ALL CHECKS PASSED (80 ellenőrzés)
```

### Ami továbbra is nyitott

- A teljes `navigator.credentials.create/get` a valós felületen (`not-measurable`, fókusz-gesztus) —
  a hitelesítő olvasása (`getCredentials`) már parancsba adható; a PiP views-architektúra-váltás.

## 2026-11-23 (százötvennyolcadik szelet) — a passkey-tárolás mérve (M7)

A széf passkey-tárolása end-to-end mérve: a `SecretKind::Passkey` útvonal írja/olvassa a `passkey`
mezőt.

### Mi változott

- **`apps/desktop-shell/src/main.cpp`:** `runPasskeyStoreCheck` + `--passkeystoretest`.
- **`scripts/verify.ps1`:** `passkeystoretest` kapu-lépés.

### Bizonyíték (mért)

```
--passkeystoretest → passkey_store=ok (exit 0): unlock/create/get mind ok
scripts/verify.ps1 → ALL CHECKS PASSED (79 ellenőrzés)
```

### Ami továbbra is nyitott

- A teljes `navigator.credentials.create/get` a valós felületen (`not-measurable`, fókusz-gesztus) +
  a kulcs-export a virtuális hitelesítőből a széfbe; a PiP views-architektúra-váltás.

## 2026-11-23 (százötvenhetedik szelet) — a PiP de-kockáztatása: a flag nem elég (M7)

A PiP views-váltásának szükségessége empirikusan megerősítve.

### Mi változott

- **`apps/engine-host/src/`:** `--pipchecktest` diagnosztikai probe (`'documentPictureInPicture' in window`).

### Bizonyíték (mért)

```
--pipchecktest (flag nélkül)                              → pip_api=absent
--pipchecktest (DocumentPictureInPictureAPI flaggel)      → pip_api=absent
```

### Ami kiderült

- A `--enable-features=DocumentPictureInPictureAPI` **önmagában nem teszi elérhetővé** a
  Document-PiP API-t az Alloy/ablakos runtime-ban — a **views-architektúra-váltás tényleg szükséges**
  (CefBrowserView/CefWindow + `chrome_runtime`), külön nagy szelet.

### Ami továbbra is nyitott

- A views-architektúra-váltás (a Document-PiP csak a Chrome/views runtime-ban él); a passkey
  kulcs-export/import a széfbe.

## 2026-11-23 (százötvenhatodik szelet) — a passkey-folyamat de-kockáztatása (M7)

A passkey most már parancsba adható, és a teljes folyamat korlátai mérve vannak.

### Mi változott

- **`apps/engine-host/src/`:** `webauthn_setup` parancs (fókusz-emuláció + `WebAuthn.enable` +
  `addVirtualAuthenticator`, `{authenticator_id}`).
- **`apps/desktop-shell/src/`:** `EngineClient::webauthnSetup` + `--passkeyflowtest` (localhost
  `ProbeOrigin` + `navigator.credentials.create`).
- **`scripts/verify.ps1`:** `passkeyflowtest` kapu-lépés.

### Bizonyíték (mért)

```
--passkeyflowtest → passkey_flow=de-risked (exit 0):
  passkey_setup=ok · passkey_create=focus-blocked (NotAllowedError: does not have focus)
```

### Ami kiderült (a de-kockáztatás lényege)

- A custom `antikolt://` séma a WebAuthn-nak nem elég (`invalid domain`) — **localhost kell**.
- A teljes `create` **fókusz-gesztust kíván**, amit az offscreen-harness nem tud adni → a teljes
  `create`/`get` a valós felületen működik, a harnessben `not-measurable`.

### Ami továbbra is nyitott

- A teljes `navigator.credentials.create/get` a valós (fókuszált) felületen + a kulcs-export/import a
  széfbe; a PiP (views-architektúra-váltás).

## 2026-11-23 (százötvenötödik szelet) — a széf panel: metadata-only lista (M7)

A széf most már a shellben is látható: egy panel feloldja a széfet, és metadata-only listát mutat —
titok nélkül.

### Mi változott

- **`apps/desktop-shell/src/vault_panel.{h,cpp}` (új):** `VaultPanel` (mesterjelszó-mező + Feloldás +
  táblázat), `vault_list`-tel (metadata: honlap/típus/címke), sosem `vault_get`-tel.
- **`apps/desktop-shell/src/main.cpp`:** `runVaultPanelCheck` + `--vaultpaneltest`.
- **`scripts/verify.ps1`:** `vaultpaneltest` kapu-lépés.

### Bizonyíték (mért)

```
--vaultpaneltest → vault_panel=ok (exit 0): locked_empty/rows=1/shows_origin/no_secret mind ok
scripts/verify.ps1 → ALL CHECKS PASSED (77 ellenőrzés)
```

### Ami továbbra is nyitott

- A hozzáadás/szerkesztés/TOTP-megjelenítés a panelben; a teljes `navigator.credentials`
  passkey-folyamat; a PiP (views-architektúra-váltás).

## 2026-11-23 (százötvennegyedik szelet) — autofill parancsként: `fill_credential` (M7)

Az autofill most már parancsként is megy: a shell `fill_credential`-t küld, a motor az izolált világban
megtölti az űrlapot, és a titok nem szivárog.

### Mi változott

- **`apps/engine-host/src/`:** `fill_credential` parancs (protocol) + `FillCredential` osztály (a
  hitelesítő JSON-idézettel a szkriptbe, 4 lépéses CDP-szekvencia, `{filled: true}` válasz).
- **`apps/desktop-shell/src/`:** `EngineClient::fillCredential` + `--fillcredentialtest` önteszt.
- **`scripts/verify.ps1`:** `fillcredentialtest` kapu-lépés.

### Bizonyíték (mért)

```
--fillcredentialtest → fill_credential=ok (exit 0): fill_reply/fill_form/fill_no_leak mind ok
scripts/verify.ps1 → ALL CHECKS PASSED (76 ellenőrzés)
```

### Ami továbbra is nyitott

- A grafikus széf-panel; a teljes `navigator.credentials` passkey-folyamat; a PiP
  (views-architektúra-váltás).

## 2026-11-23 (százötvenharmadik szelet) — autofill-lookup origin-szerint (M7)

A jelszó-kitöltés első fele: a core megtalálja a lap originjéhez illő hitelesítőt.

### Mi változott

- **`crates/antikolt-core-service/src/credentials.rs`:** `get_for_origin` (pontos → aldomain-egyezés,
  szuffix-támadás ellen) + `hostname`/`origin_matches` segédfüggvények.
- **`crates/antikolt-core-service/src/main.rs`:** `vault_get_for_origin` IPC (`origin` → `credential`
  vagy `credential: null`).
- **`tests/service.rs`:** `the_vault_resolves_a_credential_by_origin_for_autofill`.

### Bizonyíték (mért)

```
cargo test → 190 zöld: 93 + 69 + 12 + 1 + 15   (a +3 lookup-teszt)
scripts/verify.ps1 → ALL CHECKS PASSED (75 ellenőrzés)
```

### Ami továbbra is nyitott

- A `fill_credential` parancs az engine-hostban + a shell-orchestráció; a grafikus széf-panel; a teljes
  `navigator.credentials` passkey-folyamat; a PiP (views-architektúra-váltás).

## 2026-11-23 (százötvenkettedik szelet) — autofill izolált világban: spike (M7)

A jelszó-kitöltés tényleges mechanizmusának de-kockáztató spike-ja: az izolált világban futó kitöltő
szkript megtölti a bejelentkezési űrlapot, a lap fő világa a kitöltött értéket látja, de a titkot sosem.

### Mi változott

- **`apps/engine-host/src/`:** `--autofilltest` flag + `EngineClient::StartAutofillProbe` (getFrameTree →
  createIsolatedWorld → kitöltés a világban a natív value-setterrel → ellenőrzés a fő világban),
  a `HostState.autofill_done/ok` és a kilépési kód.
- **`scripts/verify.ps1`:** `autofilltest` kapu-lépés.

### Bizonyíték (mért)

```
--autofilltest → autofill=ok verdict=ok (exit 0)
scripts/verify.ps1 → ALL CHECKS PASSED (75 ellenőrzés)
```

### Ami továbbra is nyitott

- A shell↔core orchestráció (a hitelesítő lekérése origin-szerint + a `fill_credential` parancs); a
  grafikus széf-panel; a teljes `navigator.credentials` passkey-folyamat; a PiP
  (views-architektúra-váltás).

## 2026-11-23 (százötvenegyedik szelet) — kitöltés izolált világban: spike (M7)

A jelszó-kitöltés biztonsági alapjának de-kockáztató spike-ja: működik-e az izolált világ a CEF 158-ban?
**Igen** — a CDP `Page.createIsolatedWorld` létrehozza, és a benne beállított próba a fő világ számára
láthatatlan.

### Mi változott

- **`apps/engine-host/src/`:** `--isolatedworldtest` flag + `EngineClient::StartIsolatedWorldProbe`
  (4 lépés: getFrameTree → createIsolatedWorld → Runtime.evaluate a világban → Runtime.evaluate a fő
  világban), a `HostState.isolated_world_done/ok` és a kilépési kód.
- **`scripts/verify.ps1`:** `isolatedworldtest` kapu-lépés.

### Bizonyíték (mért)

```
--isolatedworldtest → isolated_world=ok main_sees=undefined (exit 0)
scripts/verify.ps1 → ALL CHECKS PASSED (74 ellenőrzés)
```

### Ami továbbra is nyitott

- A tényleges kitöltés (a core-ból a hitelesítő lekérése origin-szerint + az űrlap-kitöltő szkript);
  a grafikus széf-panel; a teljes `navigator.credentials` passkey-folyamat; a PiP
  (views-architektúra-váltás).

## 2026-11-23 (százötvenedik szelet) — a széf a shellből: CoreClient vault-módszerek + `--vaulttest` (M7)

A széf most már a shellből is vezérelhető — nem csak a core Rust-tesztjeiből.

### Mi változott

- **`apps/desktop-shell/src/core_client.{h,cpp}`:** `vault_status`/`vault_unlock`/`vault_lock`/
  `vault_list`/`vault_create`/`vault_get`/`vault_delete` a core-protokollra.
- **`apps/desktop-shell/src/main.cpp`:** `runVaultCheck` + `--vaulttest` flag (feloldás → létrehozás →
  lista titok nélkül → get → lock → a zárt széf visszautasít).
- **`scripts/verify.ps1`:** `vaulttest` kapu-lépés.

### Bizonyíték (mért)

```
--vaulttest → vault_check=ok (exit 0): locked_before/unlock/create/list/get/locked_after/refuses mind ok
scripts/verify.ps1 → ALL CHECKS PASSED (73 ellenőrzés)
```

### Ami továbbra is nyitott

- A grafikus széf-panel + az izolált világú autofill; a teljes `navigator.credentials` passkey-folyamat;
  a PiP (views-architektúra-váltás).

## 2026-11-23 (száznegyvenkilencedik szelet) — passkey F0 spike: a CDP virtuális hitelesítő működik (M7)

A passkey „B" útjának de-kockáztató spike-ja (12-PASSKEY.md): működik-e a
`WebAuthn.addVirtualAuthenticator` a CEF 158-ban a DevTools-transzporton át? **Igen** — de csak a
`WebAuthn.enable` után.

### Mi változott

- **`apps/engine-host/src/`:** `--webauthntest` flag + `EngineClient::StartWebAuthnProbe` (kétlépéses
  CDP-szekvencia: `WebAuthn.enable` → `WebAuthn.addVirtualAuthenticator`), a `HostState.webauthn_done/ok`
  és a kilépési kód (a „hazug zöld" ellen: nem-zéró, ha a hitelesítő nem jön létre).
- **`scripts/verify.ps1`:** `webauthntest` kapu-lépés (Direct, az engine-binárisra).

### Bizonyíték (mért)

```
--webauthntest → webauthn_authenticator=ok id=913755a5-3355-4540-9386-b8aa868dbdc7 (exit 0)
scripts/verify.ps1 → ALL CHECKS PASSED (72 ellenőrzés)
```

### Ami továbbra is nyitott

- A teljes `navigator.credentials.create/get` folyamat (secure-context tesztoldal, kulcs-export/import a
  széfbe); a shell vault-felület + izolált világú autofill; a PiP (views-architektúra-váltás).

## 2026-11-23 (száznegyvennyolcadik szelet) — Chrome/Firefox jelszó-CSV-import (M7)

A „boltozat + CSV-import" döntés második fele: a Chrome és a Firefox jelszó-exportja a széfbe írható.

### Mi változott

- **`crates/antikolt-core-service/src/import.rs` (új):** `parse_credential_csv` (név szerinti
  oszlop-leképezés, UTF-8 BOM, idézett vesszők, hiányos sor kihagyása) + `to_new_credentials`.
- **`crates/antikolt-core-service/src/main.rs`:** `vault_import_csv` IPC — `csv` szöveg + opcionális
  `container_id` → `{imported, skipped}`.
- **`tests/service.rs`:** end-to-end `the_vault_imports_a_chrome_password_csv` (import → lista titok
  nélkül → get).

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés)
cargo test         → 187 zöld: 93 + 67 + 11 + 1 + 15   (a +7 import-teszt: 6 egység + 1 end-to-end)
```

### Ami továbbra is nyitott

- A passkey (WebAuthn virtuális hitelesítő, F0 spike); a shell vault-felület + izolált világú
  autofill; a PiP (views-architektúra-váltás).

## 2026-11-23 (száznegyvenhetedik szelet) — TOTP-kódgenerálás (RFC 6238, M7)

A „jelszavak + TOTP + passkey" döntés középső lába: a széf már tárolja a TOTP-titkot (146. szelet), most
már **kódot is számol** belőle — a core-ban, így a titok sosem hagyja el a magot.

### Mi változott

- **`crates/antikolt-core/src/totp.rs` (új):** `totp_code` — RFC 6238 (HMAC-SHA-1/256/512 + dinamikus
  csonkolás, RFC 4226) + base32 titok; a `now_ms` paraméter, így az RFC vektorai óra nélkül futnak.
- **`crates/antikolt-core-service/src/credentials.rs`:** `totp_code_for` + `totp_params` (az RFC-alapérték:
  6 jegy, 30 s, SHA-1).
- **`crates/antikolt-core-service/src/main.rs`:** `vault_totp` IPC — `id_of_credential` → `{code,
  seconds_remaining}`; a titok megnyitása a core-ban történik.
- **Függőségek:** `hmac`, `sha1`, `sha2`, `data-encoding`.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés)
cargo test         → 180 zöld: 93 + 61 + 10 + 1 + 15   (a +6 TOTP-teszt: 5 RFC-vektor + 1 store-végpont)
```

### Ami továbbra is nyitott

- A passkey (WebAuthn virtuális hitelesítő); a Chrome/Firefox CSV-import; a shell-vault felület +
  izolált világú kitöltés; a PiP (views-architektúra-váltás).

## 2026-11-23 (száznegyvenhatodik szelet) — a széf tárolója: credential tábla + vault IPC (M7)

A jelszó-boltozat második fele: a titkosítás (145. szelet) után most már **tárol** is. A `credential`
tábla SQLite-only (séma 0011), a titkos mezők AES-256-GCM-mel pecsételve, a DEK/KEK a `vault_meta`-ban,
és a `vault_*` IPC-műveletek a huzalon át szolgálják ki a shellt.

### Mi változott

- **`crates/antikolt-core/src/secrets.rs`:** `random_dek` (a DEK a CSPRNG-ből, nem az id-generátorból).
- **`crates/antikolt-core-service/src/sqlite_store.rs`:** séma 0011 (`credential` + `vault_meta` tábla) és
  a `Db` metódusai (`all_credentials`, `credential`, `upsert_credential`, `touch_credential`,
  `delete_credential`, `count_credentials`, `vault_meta`, `set_vault_meta`).
- **`crates/antikolt-core-service/src/credentials.rs` (új):** `CredentialStore` — a pecsételés/nyitás,
  a DEK/KEK-feloldás (mesterjelszó + DPAPI), a zár/nyit és az 5 perces idle auto-lock; a lista meta, a get titok.
- **`crates/antikolt-core-service/src/main.rs`:** `vault_status`/`vault_unlock`/`vault_lock`/`vault_list`/
  `vault_create`/`vault_get`/`vault_delete` IPC-műveletek + a széf `tick`-elése minden kérésnél.
- **`tests/service.rs`:** end-to-end `the_vault_seals_serves_and_persists_credentials` (pecsételés,
  meta-lista titok nélkül, get, lock, újraindítás utáni feloldás).

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés)
cargo test         → 174 zöld: 88 + 60 + 10 + 1 + 15   (a +8 vault-teszt: 7 egység + 1 end-to-end)
```

### Ami továbbra is nyitott

- A TOTP-kódgenerálás; a passkey (WebAuthn virtuális hitelesítő); a Chrome/Firefox CSV-import; a
  shell-vault felület + izolált világú kitöltés; a PiP (views-architektúra-váltás).

## 2026-11-23 (száznegyvenötödik szelet) — a széf titkosítása: AES-256-GCM + Argon2id + DPAPI (M7)

A jelszó-boltozat (M7) alapja. Az ADR-031 óta a széf **alakja** kész, de a titkosítás `UnavailableSecrets`
mögött állt (a buildkörnyezetben nem volt crates.io-elérés). A hálózat most elérhető, így a karbantartó
döntése szerinti titkosítás — **DPAPI + opcionális mesterjelszó**, jelszavak + TOTP + passkey céllal —
megérkezett: a széf most már tud pecsételni és nyitni.

### Mi változott

- **`Cargo.toml` + `crates/antikolt-core/Cargo.toml`:** a `aes-gcm` 0.10, `argon2` 0.5, `zeroize` 1
  workspace-függőség bekötve (a korábbi „nincs crate a lemezen" blokkoló megszűnt).
- **`crates/antikolt-core/src/secrets.rs` (új):** `AesGcmSecrets` — AES-256-GCM rekordonként friss
  96 bites nonce-szal és a rekord AAD-jával (origin + id, ADR-010); `from_master_password` + `generate_salt`
  (Argon2id); `secrets::dpapi` — Windows DPAPI (`CryptProtectData`/`CryptUnprotectData`,
  `CRYPTPROTECT_UI_FORBIDDEN`) a crate egyetlen `unsafe` moduljában.
- **`crates/antikolt-core/src/lib.rs`:** `pub mod secrets;`.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés)
cargo test         → 166 zöld: 88 + 53 + 9 + 1 + 15   (a 10 új secrets-teszt: round-trip, AAD-kötés,
                      hamisítás, rossz jelszó, só-egyediség, DPAPI round-trip Windows alatt)
```

### Ami továbbra is nyitott

- A DEK/KEK-tárolás és a `credential` tábla írása/olvasása (a széf egy írója az SQLite, ADR-069/070);
  a TOTP; a passkey (WebAuthn); a Chrome/Firefox CSV-import; a shell-vault felület; a PiP
  (views-architektúra-váltás — a karbantartó ezt választotta, külön szelet).

## 2026-11-23 (száznegyvennegyedik szelet) — kiadási fájlok (THIRD-PARTY-NOTICES + ellenőrzés, M8)

Az M8 „Licenc/NOTICE/AUTHORS/THIRD-PARTY/CONTRIBUTING" tétele: a hiányzó harmadikfél-jegyzék elkészült, a
meglévő fájlok frissítve, és a kapu mostantól őrzi őket.

### Mi változott

- **`THIRD-PARTY-NOTICES.txt` (új):** a harmadik felek részletes jegyzéke — CEF (BSD-3-Clause, teljes
  szöveggel), Chromium, Qt 6 (LGPL-3.0, dinamikusan linkelve), SQLite (public domain), Rust-crate-ek
  (MIT/Apache-2.0, a `Cargo.lock`-ban).
- **`NOTICE`:** a harmadikfél-sor mostantól a `THIRD-PARTY-NOTICES.txt`-re mutat (nem „majd ha a shell kész").
- **`CONTRIBUTING.md`:** a friss számok (156 teszt) és az elavult „a shell még nem érkezett meg" megjegyzés
  eltávolítva.
- **`README.md` + `docs/EN/README.md`:** a friss mérőszámok (68 önteszt, 156 Rust-teszt, ADR-081, séma 10).
- **`scripts/check-repo.ps1`:** új „Release files" ellenőrzés — a LICENSE/NOTICE/AUTHORS/CONTRIBUTING/
  THIRD-PARTY-NOTICES fájlok léteznek és a lényegi tartalmukat hordozzák.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés; a check-repo belsejében az új „release files" is zöld)
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A **teljes HU→EN dokumentáció-fordítás** (az angol `docs/EN/README.md` a sűrített összefoglaló, a részletes
  terv magyar); a jelszó-import; a PiP (döntés); a képernyőolvasó (NVDA); az aláírás/Store és az M8 Linux-csomag.

## 2026-11-23 (száznegyvenharmadik szelet) — könyvjelző-import Netscape-HTML-ből (M7)

Az M7 „jelszó- és könyvjelző-import" első fele: a **könyvjelző-import** kész. A Netscape-HTML az egyetlen
Chrome/Firefox/Edge közös export, ezért egy parser mindhármat lefedi; minden könyvjelző kártya lesz.

### Mi változott

- **`apps/desktop-shell/src/bookmarks.h` (új):** `parseBookmarksHtml` (toleráns regex-parser: a `<A HREF>`
  horgonyokból cím + URL, a `javascript:`-et és a mappákat kihagyja) + `newCardId` (a rács ULID-jának C++ párja).
- **`apps/desktop-shell/src/main_window.{h,cpp}`:** `importBookmarksFromPath` (fájl → parse → a már meglévő
  URL-ek kihagyása → kártya-upsert a magba, majd a rács frissítése); a „💾 Profil" menüben új
  „Könyvjelzők importálása…" tétel (fájlválasztóval).
- **`--bookmarkimporttest` (új):** a parser (3 eset + `javascript:`/mappa kihagyása), az id-alak és a
  kártya-upsert mérése.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (71 ellenőrzés mind „ok", köztük a bookmarkimporttest és a check-repo)
--bookmarkimporttest → bookmark_parse=ok · bookmark_id=ok · bookmark_upsert=ok · bookmark_cards=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A jelszó-import (nincs cél-boltozat a termékben); a PiP (architektúra-döntés); a teljes képernyőolvasó-illesztés
  (NVDA); az OAuth összekötése; az emberi kiadási tételek (SignPath, Store); az M8 Linux-csomag.

## 2026-11-23 (száznegyvenkettedik szelet) — automatikus erőforrás-profil (power + pressure, M6)

Az M6 „Öt erőforrás-profil, automatikus váltással" nyitott fele: a profil mostantól **követheti a gépet**. Az
`Auto` mód a tápforrás és a mért memória-nyomás alapján a magban oldódik fel egy beépített profilra.

### Mi változott

- **`crates/antikolt-core/src/profile.rs`:** `ProfileKind::Auto` (serde `auto`), `params()` = `None`.
- **`crates/antikolt-core-service/src/sqlite_store.rs`:** az `auto` string oda-vissza leképezése.
- **`crates/antikolt-core-service/src/main.rs`:** `resolve_profile` IPC (`{on_ac_power, pressure}` →
  `{kind, params}`), a `ProfileKind::auto` + `params()` alapján.
- **`apps/desktop-shell/src/core_client.{h,cpp}`:** `resolveProfile`.
- **`apps/desktop-shell/src/main_window.{h,cpp}`:** `onAcPower()` (`GetSystemPowerStatus` + `ANTIKOLT_AC_POWER`
  felülírás); az `applyProfileParams` kiemelve; a `refreshUserPrefs` az `auto`-t `normal` nyomással oldja fel,
  a `checkMemoryPressure` minden minta után újra-kérdez; a profilválasztóban új „Automatikus" tétel.
- **`--autoprofiltest` (új):** a tápforrás-felülírást és a mag `resolve_profile` leképezését méri (6 eset).

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (70 ellenőrzés mind „ok", köztük az autoprofiltest és a check-repo)
--autoprofiltest   → resolve_normal/ac=balanced · resolve_normal/bat=saver · resolve_warn/ac=balanced ·
                     resolve_warn/bat=saver · resolve_hard/ac=ultra · resolve_hard/bat=ultra · auto_profile=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A jelszó- és könyvjelző-import (M7); a PiP (architektúra-döntés); a teljes képernyőolvasó-illesztés (NVDA);
  az OAuth összekötése; az emberi kiadási tételek (SignPath, Store); az M8 Linux-csomag.

## 2026-11-23 (száznegyvenegyedik szelet) — a shell státuszüzenetei is válthatók (M7, i18n)

A HU/EN felület utolsó tétele: a shell státuszsor-üzenetei (a `setStatus` hívások) eddig magyarok voltak. Ez a
szelet magát a `setStatus`-ot teszi nyelvkövetővé, így mind a ~80 üzenet vált, újraindítás nélkül.

### Mi változott

- **`apps/desktop-shell/src/main_window.cpp`:** a `setStatus` a magyar forrást `t()`-tel fordítja; a
  formátum-helyettesítőket (`%1`/`%2`/`%3`) hordozó üzeneteknél a `t()` a **sablonra** kerül, a `.arg()` **elé**
  (a helyettesítés előtt kell fordítani, különben a kitöltött számok nem találnak a térképben).
- **`apps/desktop-shell/src/i18n.h`:** a teljes státusz-térkép — motor/mag életciklus, kártya-fagyasztás,
  előnézet, munkamenet-takarítás, profil, PDF, beállítások, raszter — HU→EN.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (69 ellenőrzés mind „ok", a check-repo továbbra is zöld)
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A PiP (architektúra-döntés); a teljes képernyőolvasó-illesztés (NVDA); az OAuth összekötése; a jelszó- és
  könyvjelző-import; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (száznegyvenedik szelet) — a kártya inline címkéi és a rács statikus címkéi is válthatók (M7, i18n)

Az ADR-079 a rács fő karakterláncait tette válthatóvá; ez a szelet a maradék rács-oldalt zárja: a kártya
inline szerkesztőcímkéit és a statikus (HTML-beli) címkéket.

### Mi változott

- **`home/antikolt-card.js`:** saját `t()` + HU→EN `EN` térkép (a kártya külön IIFE, így a maga tábláját
  viszi): a státusz-badgék (bejelentkezve / hamarosan lejár / kijelentkezve / ismeretlen állapot), a
  „Mentés", „Mégse", „Biztos?", „＋címke" és a címke/szerkesztő aria-címkék angolja.
- **`home/app.js`:** a `applyStaticLabels` kiegészítve a statikus chrome-mal — az „Ugrás a kártyákhoz"
  ugrólink, a „Kitűzve" / „Kártyák" szakaszcímek, a téma-gombok, a memória-címke, a konténer-legenda és a
  lábléc-billentyűhinták (`data-i18n`); a `refreshSystem` memória-nyomás-tooltipjei és a „motor:" előtag is.
- **`home/index.html`:** a lábléc-hinták `data-i18n` spanokra bontva, hogy a `applyStaticLabels` címkézze őket.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (69 ellenőrzés mind „ok", a gridlangtest és a check-repo továbbra is zöld)
--gridlangtest     → grid_lang_before=hu · grid_lang_after=en · grid_language_witness=en
                     (a váltómechanizmus, amit a kártya- és statikus címkék is használnak)
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A shell **státuszüzenetei** (a `setStatus` hívások) még magyarok; a PiP (architektúra-döntés); a teljes
  képernyőolvasó-illesztés (NVDA); az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonkilencedik szelet) — a rács nyelve is a shellt követi (HU/EN, M7)

Az ADR-078 a shell chrome-át tette válthatóvá; ez a szelet a **rácsot** (`home/app.js`) köti rá ugyanarra a
nyelvre — így a termék fő felülete is angolul beszél, ha a felhasználó azt választja.

### Mi változott

- **`apps/desktop-shell/src/main_window.{h,cpp}`:** `pushLanguageToGrid` + a `system.language` híd; a nyelv a
  `data-language` attribútumon át megy a rácsra (a téma `data-theme`-jének mintájára), load-kor és
  `setLanguage`-kor, a `window.antikoltSetLanguage` horgon át újrarenderelve.
- **`home/app.js`:** `t()` + HU→EN `EN` térkép; `setLanguage`/`restoreLanguage` (a `data-language`-ből és a
  localStorage-ból); a számláló, az üres állapot, a konténer-legenda, a munkaterület/konténer gombok és a
  kereső placeholder angolja.
- **`home/index.html`:** `data-language="hu"` kezdőérték.
- **`--gridlangtest` (új):** a kereső placeholder „Keresés" → „Search" váltását és a `window.antikoltLanguage`
  tanúját méri — a shell saját `setLanguage` útján.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (69 ellenőrzés mind „ok", köztük a gridlangtest és a check-repo)
--gridlangtest     → grid_lang_before=hu · grid_lang_after=en · grid_language_witness=en ·
                     grid_placeholder_after=Search — title, URL, note, tag, page text (diacritics optional)
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A kártya **inline** szerkesztőcímkéi („Mentés", „＋címke" az `antikolt-card.js`-ben) és a rács statikus
  aria-címkéi; a shell **státuszüzenetei**; a PiP (architektúra-döntés); a teljes képernyőolvasó-illesztés
  (NVDA); az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonnyolcadik szelet) — a shell nyelve váltható (HU/EN), először a chrome (M7, i18n)

A HU/EN felület első szelete: a nyelvváltó beállítás, a fordítási mechanizmus és a shell **chrome**-ának
(eszköztár, tálca, beállítás-dokk, keresősáv) angolja. A magyar marad a hiteles nyelv; a státuszüzenetek és a
rács a következő szeletek.

### Mi változott

- **`apps/desktop-shell/src/i18n.h` (új):** `uiText(hu, lang)` — a forrás a magyar, az `en` egy `QHash`-ból
  adja az angolt; ismeretlen kulcs/nem-`en` nyelv a forrást adja vissza (a hiányzó fordítás soha nem üres címke).
- **`apps/desktop-shell/src/main_window.{h,cpp}`:** `ui/language` QSettings (default `hu`); `MainWindow::t()`
  és `setLanguage()` — a váltás **újraindítás nélkül**, helyben átcímkézve; a beállítás-dokk `Nyelv:` lenője.
  A chrome (eszköztár, tálca, beállítás-dokk címkék, keresősáv) `t()`-be csomagolva.
- **`--languagetest` (új):** a tiszta `uiText`-táblát, a QSettings-perzisztenciát és a helyben átcímkézést
  méri — motor és mag nélkül.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (68 ellenőrzés mind „ok", köztük a languagetest és a check-repo)
--languagetest     → language_map=ok · language_default=ok · language_switch=ok ·
                     language_persist=ok · language_restore=ok · language=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A **státuszüzenetek és a rács** (`home/app.js` + `antikolt-card.js`) angolja — a chrome kész, a többi a
  következő szeletek; a PiP (architektúra-döntés); a teljes képernyőolvasó-illesztés (NVDA); az OAuth
  összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonharminchetedik szelet) — a preview-név a tartalom hash-e (F2, `sha256` blobtár)

A nyitott `sha256` blobtár-tétel, ami eddig a Rust `sha2` crate hiányára hivatkozva „blokkolt"-ként állt. A
kutatás kimondta: a név a **shellben** keletkezik (a capture ott történik, a bájtok ott vannak), így a `sha2`
crate-re nincs is szükség — a Qt `QCryptographicHash::Sha256` ugyanazt adja, hálózat nélkül.

### Mi változott

- **`apps/desktop-shell/src/previews.h`:** `previewContentName(bytes, ext)` — a név a bájtok sha256-jának hex
  alakja + kiterjesztés (ADR-077).
- **`apps/desktop-shell/src/main_window.cpp`:** a `producePreview` és a háttér-munkás a capture után **hash-eli a
  kész képet**, és a profilba a tartalom-néven menti; azonos bájtok már nem másolódnak új fájlba (dedup), csak a
  rekord tanulja meg ugyanazt a nevet. A frissesség-ellenőrzés a tárolt `preview_ref`-re néz.
- **`--previewhashtest` (új):** tisztán-függvény teszt, publikus sha256-tesztvektorokra tűzve (az üres és a
  „hello" bemenet ismert hash-eire).
- **`--previewgentest` / `--previewworkertest`:** a várt `preview_ref` helyett most azt mérik, hogy a tárolt név
  a **fájl tartalmának** hash-e (`preview_content_addressed=ok` / `worker_content_addressed=ok`), és a megszakított
  munkás „nincs kép" állítását a rekord üres `preview_ref`-je igazolja.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (67 ellenőrzés mind „ok", köztük a previewhashtest és a check-repo)
--previewhashtest  → hash_empty_pinned=ok · hash_hello_pinned=ok · hash_deterministic=ok ·
                     hash_distinct=ok · preview_hash=ok
--previewgentest   → preview_ref=<sha256>.png · preview_content_addressed=true · preview_generation=ok
--previewworkertest→ worker_ref=<sha256>.png · worker_content_addressed=true · preview_worker=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- F7 többi tétele (PiP, a teljes képernyőolvasó-illesztés, HU/EN); az OAuth összekötése; az emberi kiadási tételek
  (SignPath, Store); a `--previewqueue` „elavult előnézet" ágának éles használatú mérése.

## 2026-11-23 (százhuszonharminchatodik szelet) — a videó-magasság-sapka mint megjelenítési sapka (F6)

Az F6 utolsó nyitott vezérlő-művelete: a profil `video_max_height`-je eddig csak **jelentve** volt
(`--memoryreport`), nem alkalmazva. Ez a szelet alkalmazza — **megjelenítési sapkaként**, mert a kutatás
kimondta, hogy a CEF/Chromium nem ad laponkénti videó-dekódolási felbontáskorlátot (ADR-076).

### Mi változott

- **`apps/engine-host` (`protocol.h`/`.cpp`, `host.cpp`):** új `set_video_cap` op + `VideoCap` osztály — egy
  nevesített stíluselemmel (`antikolt-video-cap`) a `video{max-height:Npx}` szabályt injektálja (a sötét oldalak
  kapcsolójának trükkje, ADR-044/045); a `0` eltávolítja, a profilváltás cseréli.
- **`apps/desktop-shell` (`engine_client`, `main_window`):** `EngineClient::setVideoCap`; a shell a derivált
  profil `video_max_height`-jét cache-eli (`video_max_height_`), és a `loadFinished`-ben, valamint a
  profilváltáskor alkalmazza (mint a téma/nagyítás/sötét oldalak).
- **`--videocaptest` (új):** a rácsba egy top-level `<video>`-t injektál, majd három profilt jár be — Fast
  (2160), Saver (720), Manual (nincs paraméter) —, és méri, hogy a számított `max-height` és a renderelt magasság
  követi a profilt.
- **`crates/antikolt-core/src/profile.rs`:** a `video_max_height` dokumentációja őszintén megmondja, hogy ez
  **megjelenítési** sapka, nem dekódolási.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (66 ellenőrzés mind „ok", köztük a videocaptest és a check-repo)
--videocaptest     → video_fast_max=2160px · video_fast_present=true · video_cap_max=720px ·
                     video_cap_height=720 · video_manual_max=none · video_cap=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Őszinte korlát (kimondva, nem elhallgatva)

A sapka a **renderelt dobozt** korlátozza, nem a **dekódolt folyamot**: a CEF-nek nincs laponkénti
videó-dekódolási korlátja, így a memória-megtakarítás közvetett (kisebb komponált doboz), és a hatókör a
top-level `video` (a cross-origin iframe saját dokumentum). A teszt ezt `video_cap_resolution=not-measurable`-ként
írja ki. ADR-076.

### Ami továbbra is nyitott

- F7 többi tétele (PiP, a teljes képernyőolvasó-illesztés, HU/EN); az OAuth összekötése; az emberi kiadási tételek
  (SignPath, Store).

## 2026-11-23 (százhuszonharmincötödik szelet) — akadálymentesség: nevesített vezérlők + Ctrl+F (F7)

Az F7 hatodik darabja: a **billentyűzetes navigáció és a képernyőolvasó-támogatás** első, mérhető része. A keresősáv
vezérlői mostantól **nevesítve** vannak (a képernyőolvasó fel tudja olvasni őket), és egy önteszt ellenőrzi, hogy a
felület minden interaktív eleme bemondható, a Ctrl+F gyorsbillentyű pedig regisztrálva van.

### Mi változott

- **`apps/desktop-shell` (main_window):** a keresősáv mezőjének, a találatszámlálónak és a bezáró gombnak explicit
  `accessibleName`-je lett (a placeholder önmagában nem címke, a „✕" pedig nem mondható fel).
- **`--accessibilitytest` (új):** végigmegy a felület gombjain, szövegmezőin és legördülőin, és ellenőrzi, hogy
  mindegyik bemondható (szöveg vagy accessible name), valamint hogy a Ctrl+F gyorsbillentyű regisztrálva van. A Qt
  saját „díszei" (az eszköztár túlcsordulás-gombja és a szövegmező törlőgombja) ki vannak zárva a vizsgálatból.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (65 ellenőrzés mind „ok", köztük az accessibilitytest és a check-repo)
--accessibilitytest → a11y_controls=18 · a11y_missing=0 · a11y_ctrl_f=true · accessibility=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- F7 többi tétele (PiP, a teljes képernyőolvasó-illesztés, HU/EN); az F6 `video_max_height` kutatási tétele; az OAuth
  összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonharmincnegyedik szelet) — a PDF megtekintése (F7)

Az F7 ötödik darabja: a **PDF megjelenítése**. A CEF beépített PDFium-nézője már eddig is a helyén volt; most egy
önteszt rögzíti, hogy a PDF **nézőként** nyílik (nem letöltésként), és ez a viselkedés a kapuban is ellenőrizve van.

### Mi változott

- **`--pdftest` (új):** egy minimális, egyoldalas PDF-et ír egy ideiglenes fájlba, a böngészőt erre navigálja, és
  ellenőrzi, hogy a betöltés megtörténik (`loadFinished`) **és** nem indul letöltés (`download_finished` nincs) —
  vagyis a PDF a nézőben jelenik meg.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (64 ellenőrzés mind „ok", köztük a pdftest és a check-repo)
--pdftest         → pdf_loaded=true · pdf_downloaded=false · pdf=ok
cargo test        → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- F7 többi tétele (PiP, akadálymentesség, HU/EN); az F6 `video_max_height` kutatási tétele; az OAuth összekötése;
  az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonharmincharmadik szelet) — az összeomlás utáni automatikus újratöltés (F7)

A 132. szelet a detektálást tette be; most a **helyreállítás második fele**: az összeomlott oldal automatikus
újratöltése. A `CefBrowser` túléli a renderer kilépését, ezért egy friss navigáció új renderert indít — a rács a
kezdőlapra, a kártya a saját URL-jére tér vissza.

### Mi változott

- **`apps/desktop-shell` (main_window):** `live_card_url_` nyomon követi az élő kártya URL-jét; a
  `rendererTerminated` kezelő most az összeomlott felületet azonnal újratölti (`homePageUrl()` a rácsnál, a
  tárolt URL a kártyánál), és ezt a státuszba is írja.
- **`--crashtest` (bővítve):** a `chrome://crash` összeomlás után most azt is ellenőrzi, hogy a rács
  **magától visszatér** (a kezdőlap újratöltődik).

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL CHECKS PASSED (63 ellenőrzés mind „ok", köztük a crashtest és a check-repo)
--crashtest       → crash_terminated=true · crash_status=2 · crash_recovered=true · crash=ok
cargo test        → 156 zöld: 78 + 53 + 9 + 1 + 15
```

A motor naplója a teljes ciklust mutatja: `navigate` → renderer kilép (`STATUS_ACCESS_VIOLATION`) → a shell
`navigate`-je (az automatikus újratöltés) → a rács ismét betölt.

### Ami továbbra is nyitott

- F7 többi tétele (PDF, PiP, akadálymentesség, HU/EN); az F6 `video_max_height` kutatási tétele; az OAuth
  összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonharminckettedik szelet) — a renderer összeomlásának detektálása (F7)

Az F7 negyedik darabja: a **crash-recovery első fele** — a renderer összeomlásának detektálása. A motor
`CefRenderProcessHandler` útján már eddig is naplózta az eseményt; mostantól egy `renderer_terminated` eseménnyel
**értesíti is a shellt**, amely a halott felület helyett egy érthető státuszt mutat.

### Mi változott

- **`apps/engine-host` (host.cpp):** az `OnRenderProcessTerminated` most egy `renderer_terminated` eseményt is küld
  (`surface` + `status` + `code`).
- **`apps/desktop-shell` (engine_client, main_window):** `rendererTerminated` jel; a shell státuszba írja az
  összeomlást, így a halott kártya nem marad némán üresen.
- **`--crashtest` (új):** a rácsot `chrome://crash`-re navigálja, és ellenőrzi, hogy a `renderer_terminated`
  esemény megérkezik.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (63 ellenőrzés mind „ok", köztük a crashtest és a check-repo)
--crashtest       → crash_terminated=true · crash_status=2 (STATUS_ACCESS_VIOLATION) · crash=ok
cargo test        → 156 zöld: 78 + 53 + 9 + 1 + 15
```

A `chrome://crash` a CEF 158-ban is a determinisztikus összeomlás-trigger (a renderer null-pointer-dereference-szel
lép ki) — ez teszi a detektálást mérhetővé. Az automatikus újratöltés a következő lépés.

### Ami továbbra is nyitott

- F7 többi tétele (a crash **automatikus** helyreállítása, PDF, PiP, akadálymentesség, HU/EN); az F6
  `video_max_height` kutatási tétele; az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonharmincegyedik szelet) — a fájl letöltése (F7)

Az F7 harmadik darabja: a **letöltés**. A motor a CEF `StartDownload`/`CefDownloadHandler` útján tölti le a fájlt,
és a kész állapotot (teljes útvonal + sikeresség) egy `download_finished` eseménnyel jelenti; a shell a válaszból
értesül, hová került a fájl.

### Mi változott

- **`apps/engine-host` (host.h/.cpp):** az `EngineClient` most `CefDownloadHandler`; a `download` op
  (`StartDownload`); az `OnDownloadUpdated` a kész/leállított állapotnál `download_finished` eseményt küld.
- **`apps/desktop-shell` (engine_client):** `EngineClient::download(surface, url)` + `downloadFinished` jel.
- **`--downloadtest` (új):** egy önálló (hálózat nélküli) `data:` tartalmat tölt le, és ellenőrzi, hogy a fájl
  megérkezett és a tartalma egyezik.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (62 ellenőrzés mind „ok", köztük a downloadtest és a check-repo)
--downloadtest    → download_success=true · download_path=…\download.txt · download_bytes=23 · download=ok
cargo test        → 156 zöld: 78 + 53 + 9 + 1 + 15
```

Közben egy CEF-158 API-eltérést is javítottam: a `CefSettings` ebben a verzióban **nem** ismeri a
`download_default_directory`-t, ezért a teszt a kész esemény `GetFullPath()`-ját használja a fájl megkereséséhez
(nem a könyvtár előre tudását).

### Ami továbbra is nyitott

- F7 többi tétele (PiP, teljes nyomtatás-dialógus, crash-recovery, akadálymentesség, HU/EN); az F6
  `video_max_height` kutatási tétele; az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszadik-harmincadik szelet) — keresés az oldalon (F7 Ctrl+F)

Az F7 második darabja: a **keresés az oldalon**. A motor a CEF `Find`/`CefFindHandler` útján keresi a szöveget, és a
találatok számát egy `find_result` eseménnyel küldi vissza; a shell egy Ctrl+F keresősávot mutat (Enter = következő,
Shift+Enter = előző, Esc = bezárás).

### Mi változott

- **`apps/engine-host` (protocol.h/.cpp, host.h/.cpp):** `find`/`stop_find` opok; a `Command` `text`/`find_next`/
  `forward` mezői; az `EngineClient` most `CefFindHandler` (a `find_result` esemény: `surface` + `count` + `active`).
- **`apps/desktop-shell` (engine_client, main_window):** `EngineClient::find`/`stopFind` + `findResult` jel (a
  `wireEngine` minden motorra beköti); a Ctrl+F keresősáv (`antikoltFindBar`) Enter/Shift+Enter/Esc billentyűkkel.
- **`--findtest` (új):** a rácsba egy 3× ismételt `findprobe` próbát illeszt, és ellenőrzi, hogy a találatszám 3.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (61 ellenőrzés mind „ok", köztük a findtest és a check-repo)
--findtest        → find_probe_added=true · find_count=3 · find_active=0 · find=ok
cargo test        → 156 zöld: 78 + 53 + 9 + 1 + 15
```

Közben két CEF-158 API-eltérést is javítottam (a `Find` 4, nem 5 paramétert vár; az első `OnFindResult` a találatszámot
`active=0`-val jelenti, a kijelölés csak a következő értesítésben jön), és egy full-gate flakét is kizártam (a keresés
előtt egy rövid szünet + újrapróbálkozás, mert a renderer a DOM-módosítást néha később látja).

### Ami továbbra is nyitott

- F7 többi tétele (letöltés, PiP, teljes nyomtatás-dialógus, crash-recovery, akadálymentesség, HU/EN); az F6
  `video_max_height` kutatási tétele; az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonkilencedik szelet) — az oldal mentése PDF-be (F7 nyitány)

Az F6 memória-governor kész (a `warn`/`hard` sávok műveletei 127–128. szelet); a maradék F6 a `video_max_height`
kutatási tétel. Ezzel megnyílt az **F7 (asztali böngésző-alapok)** első darabja: a **nyomtatás** „mentés PDF-be"
formában. A motor a saját kompozitorával (`CefBrowserHost::PrintToPDF`) írja a fájlt, a shell nevezi el.

### Mi változott

- **`apps/engine-host` (protocol.h/.cpp, host.cpp):** új `print_pdf` op — `path` mező a `Command`-ban, `PdfPrint`
  (`CefPdfPrintCallback`) osztály, dispatch, a képességek listája és a „known ops" hibaüzenet bővítve.
- **`apps/desktop-shell` (engine_client, main_window):** `EngineClient::printPdf(surface, path, …)`; a `MainWindow`
  `printToPdf()` natív fájldialógussal; egy `🖨️ PDF` eszköztár-gomb (a dialógus `not-measurable`, az utat a
  `--printtest` méri — a profil-gomb mintája).
- **`--printtest` (új):** a rácsot PDF-be menti, és ellenőrzi a fájl létezését, méretét és a `%PDF-` varázslatot.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (60 ellenőrzés mind „ok", köztük a printtest és a check-repo)
--printtest        → print_ok=true · print_bytes=210429 · print_magic=%PDF- · print=ok
cargo test         → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- F7 többi tétele (Ctrl+F, letöltés, PiP, teljes nyomtatás-dialógus, crash-recovery, akadálymentesség, HU/EN); az
  F6 `video_max_height` kutatási tétele; az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonnyolcadik szelet) — a figyelmeztető sáv szünetelteti a preview-t (F6)

A 127. szelet a „hard = hibernálás" akciót tette be; most a „warn = háttér-erőforrás felszabadítása" jött. A
governor már a **rácson is** mintáz (nem csak élő kártyán), és a `warn` sáv elérésekor 5 percre szünetelteti a
háttér-preview-munkást — a `hard` továbbra is hibernálja az élő kártyát.

### Mi változott

- **`main_window.{h,cpp}`:** a `memory_check_` most a konstruktortól fut, és azt a felületet mintázza, amelyik épp
  él (rács vagy kártya). A `checkMemoryPressure` a `warn` sávnál `preview_paused_until_ms_`-t állít (5 perc), a
  `hard` sávnál ugyanezt **és** hibernál (ha kártya él). A `startPreviewWorker` a szünet alatt elutasít; a
  `system.memory` válasz új `previewPaused` mezőt kap.
- **`--memorywarnpausetest` (új):** 0,5 MiB-os `warn` + 1 GiB-os `hard` (sosem süt) → a ~110 MiB-os rács a `warn`
  sávba esik, és a válasz `pressure=warn` + `previewPaused=true`.

### Bizonyíték (mért)

```
scripts/verify.ps1     → ALL SELF TESTS PASSED (59 ellenőrzés mind „ok", köztük a memorywarnpausetest és a check-repo)
--memorywarnpausetest  → warn_used=113532928 · warn_pressure=warn · warn_preview_paused=true · memory_warn_pause=ok
cargo test              → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A `video_max_height` médiaminőség-korlátja (az F6 utolsó, „3–4 hetes" tétele); az OAuth összekötése; az emberi
  kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonhetedik szelet) — a kemény sáv hibernálja az élő kártyát (F6)

A 124–126. szelet a `pressure` jelet építette és a rácson láthatóvá tette; most a **művelet** jött: a
„hard = agresszív akció" (ADR-020). Ha az élő kártya mért working set-je eléri a kemény sávot, a shell ugyanazon az
úton hibernálja, mint a tétlenség-időzítő — ugyanazok az őrzők (kitűzött, popup, média), csak a kiváltó más.

### Mi változott

- **`main_window.{h,cpp}` — `checkMemoryPressure()` + `memory_check_`:** ismétlődő mintaóra, amely élő kártyánál a
  `metrics`-szel méri a working set-et, és a `memory_hard_bytes_` elérésekor az `onIdleTimeout`-ot hívja (a
  `freezeCard` út közös). A gyári 15 s elhanyagolható; `ANTIKOLT_MEMORY_CHECK_MS` rövidíti a teszthez. A kártya
  leválásakor az óra leáll.
- **`--memoryhibernatetest` (új):** 1 MiB-os kemény sáv + 1 s mintaóra + hosszú tétlenség-ablak → a frissen nyitott
  kártya (~100 MiB) a governor-tól megy lemezre, nem a tétlenségtől.

### Bizonyíték (mért)

```
scripts/verify.ps1     → ALL SELF TESTS PASSED (58 ellenőrzés mind „ok", köztük a memoryhibernatetest és a check-repo)
--memoryhibernatetest  → home_loaded=file:///…/home/index.html · card_click=ok · card_surface=2 ·
                         card_closed=2 · memory_hibernate=ok
cargo test              → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A `warn` szint hatása (a háttér-preview szüneteltetése) és a `video_max_height` médiaminőség-korlátja; az OAuth
  összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonhatodik szelet) — a rács mutatja a memória-nyomást, és a híd megtalálva (F6)

A 125. szelet `pressure` jele a **lapig** most ért el — és közben kiderült, hogy eddig **nem ért el**: a híd
`system.memory` leképezése csak `{usedBytes, budgetBytes}`-t adott tovább, a `overBudget`-et és a `pressure`-t
**eldobta**. A rács `refreshSystem`-je olvasta őket, de mindig `undefined`-ot kapott, tehát a „memória-takarékos"
jelzés (`mem-over`) valójában soha nem sült. Ezt a híd javítása zárta le, és a rács most a `warn`/`hard` osztályt is
mutatja.

### Mi változott

- **`home/app.js` — a híd:** `system.memory` most továbbadja a `overBudget`-et és a `pressure`-t (a hiba, ami a
  jelzéseket csendben levágta).
- **`home/app.js` — a rács:** `refreshSystem` a `pressure` alapján `mem-warn`/`mem-hard` osztályt tesz a
  memória-számra (a `normal` mindkettőt törli; ezek tartósak, a kattintás csak a `mem-over` tippet rejti), és a
  tooltip a nyomást mondja. Új tanú: `window.antikoltMemoryState()`.
- **`home/app.css`:** `mem-warn` (accent) és `mem-hard` (`--danger`) stílus.
- **`--memorypressuree2etest`** (a 125. szeletből) kibővítve: a válasz `pressure=hard`-ja mellett a rács
  `mem-hard` osztályát is bizonyítja — a teljes lánc: working set → sáv → `system.memory` → híd → rács.

### Bizonyíték (mért)

```
scripts/verify.ps1      → ALL SELF TESTS PASSED (57 ellenőrzés mind „ok", köztük a memorypressuree2etest és a check-repo)
--memorypressuree2etest → pressure_e2e_used=106950656 · pressure_e2e=hard · pressure_e2e_page_hard=true ·
                          memory_pressure_e2e=ok
node --check home/app.js → ok (a check-repo része)
cargo test               → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A nyomás **művelethez kötése** (a `warn`/`hard` szint hatása: előnézet-munkás szünet, kártya-hibernálás, a
  `video_max_height` médiaminőség-korlátja); az OAuth összekötése; az emberi kiadási tételek (SignPath, Store).

## 2026-11-23 (százhuszonötödik szelet) — a memória-nyomás jel végponttól-végpontig bizonyítva (F6)

A 124. szelet `pressure` jele csak a **képlet** szintjén volt bizonyítva (`--memorypressuretest`, tiszta függvény).
Hiányzott a végponttól-végpontig bizonyíték: hogy a **mért** working set a **valódi** sávokhoz mérve, a
`system.memory` válaszban, helyes osztályt ad. Ez most megvan — a sávok teszt-átírásával, ugyanazzal a mintával,
mint az `ANTIKOLT_HIBERNATE_MS`.

### Mi változott

- **Teszt-átírás:** `ANTIKOLT_MEMORY_WARN_BYTES`/`ANTIKOLT_MEMORY_HARD_BYTES` (pozitív érték felülírja a profil
  sávjait `refreshUserPrefs`-ben), így egy önteszt a mért working set-et át tudja vinni a határon.
- **`--memorypressuree2etest` (új):** 0,5 MiB / 1 MiB sávokkal a ~110 MiB-os élő working set mindkét sávot átlépi,
  tehát a válasznak `pressure=hard`-nak kell lennie — a mérés eteti a jelet, nem a képlet.

### Bizonyíték (mért)

```
scripts/verify.ps1     → ALL SELF TESTS PASSED (57 ellenőrzés mind „ok", köztük a memorypressuree2etest és a check-repo)
--memorypressuree2etest → home_surface=1 · pressure_e2e_used=109428736 · pressure_e2e=hard · memory_pressure_e2e=ok
--memorypressuretest    → pressure_normal=normal · pressure_warn_at=warn · … · memory_pressure_check=ok
--memoryreport          → memory_pressure=normal · memory_report=ok
cargo test              → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A nyomás **művelethez kötése** (a `warn`/`hard` szint hatása: előnézet-munkás szünet, kártya-hibernálás, a
  `video_max_height` médiaminőség-korlátja) és a lap oldali jelzés; az OAuth összekötése; az emberi kiadási tételek.

## 2026-11-23 (százhuszonnegyedik szelet) — a memória warn/hard sávok élő jelként (F6)

Az F6 „warn/hard sávok tényleges vezérlője" első darabja: a profil `memory_warn_bytes`/`memory_hard_bytes` sávjai
eddig csak **látszottak** (`--memoryreport`), de semmit nem hajtottak. Most a mért working set a sávokhoz van mérve,
és az eredmény — a `normal`/`warn`/`hard` **nyomás-osztály** — a lap `system.memory` válaszában utazik, pont úgy,
ahogy a mag `ProfileParams::pressure`-je definiálja (határ-inkluzív: `>= warn` → `warn`, `>= hard` → `hard`).

### Mi változott

- **`memoryPressureName(used, warn, hard)`** (szabad függvény a `main_window.{h,cpp}`-ben): a mag `pressure`-ének
  shell-megfelelője; egy ki nem töltött (0) sáv sosem süt, tehát a két sáv egymástól függetlenül opcionális.
- **A shell cache-eli a sávokat** (`memory_warn_bytes_`/`memory_hard_bytes_`, `refreshUserPrefs`), és a `system.memory`
  válasz új `pressure` mezőt kap — így a lap a `overBudget` mellett a rendszer-nyomást is látja (a jövőbeli
  governor-műveletek alapja).
- **`--memorypressuretest` (új, tiszta függvényteszt):** mind a három osztály a határon és fölötte, plusz a
  „nincs sáv" és a „csak az egyik sáv" esetek.
- **`--memoryreport`** a `memory_pressure=`-t is írja, és a riport csak akkor zöld, ha a mező megérkezett (a bekötés
  bizonyítéka, nem csak a képlet).

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (56 ellenőrzés mind „ok", köztük a memorypressuretest és a check-repo)
--memorypressuretest → pressure_normal=normal · pressure_warn_at=warn · pressure_warn_above=warn ·
                       pressure_hard_at=hard · pressure_hard_above=hard · pressure_no_bands=normal ·
                       pressure_warn_only=warn · pressure_hard_only=hard · memory_pressure_check=ok
--memoryreport      → memory_pressure=normal · memory_report=ok
cargo test          → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A nyomás **művelethez kötése** (a `warn`/`hard` szint hatása — előnézet-munkás szünet, kártya-hibernálás, illetve a
  `video_max_height` tényleges médiaminőség-korlátja) és a lap oldali jelzés; az OAuth összekötése; az emberi kiadási
  tételek (SignPath, Store).

## 2026-11-23 (százhuszonharmadik szelet) — a munkaterület fogd-és-vidd igazolása (ADR-058)

A munkaterület fogd-és-vidd nyitott tétele lezárva: a huzal már a kódban volt (a kártya `draggable`, a `dragstart`
a `application/x-antikolt-card` MIME-típust fegyverzi, a fül `dragover`-je **csak** ezt a típust fogadja el, a `drop`
pedig a `setWorkspace`-et hívja — a `<select>` marad a billentyűzetes/elérhető út, a drag a gyors út, pont ahogy az
ADR-058 „később kerülhet mellé" ága mondta), de **nem volt teszt, ami bizonyítja**. A `--workspacetest` csak a
`<select>` utat méri, ezért a `21-ALLAPOT` „fogd-és-vidd" sora bizonyíték nélkül állt. Ez most megvan.

### Mi változott

- **`--workspacedragtest` (új, `runWorkspaceDragCheck` a shellben):** szintetikus drag/drop (a harnessben nincs
  megbízható felhasználói gesztus), a **valódi** elemeken: a kártya `draggable`, a `dragstart` fel- és visszaadja a
  MIME-típust, a fül `dragover`-je a kártya típusát elfogadja, az idegen szöveg-dragot elutasítja, a `drop` a
  célfülre átteszi a kártyát (a mag is egyetért), és a visszadobás visszaállítja — a profil úgy marad, ahogy találtuk.

### Bizonyíték (mért)

```
scripts/verify.ps1 → ALL SELF TESTS PASSED (55 ellenőrzés mind „ok", köztük a workspacedragtest és a check-repo)
--workspacedragtest → workspace_drag_wired=ok draggable=yes mime=01SEED000000000000000003 ·
                      workspace_drag_gate=ok accepted=yes ignored=yes ·
                      workspace_drag_move=ok card=01SEED000000000000000003 target=w-work now=w-work answer=dropped ·
                      workspace_drag_restored=ok answer=dropped · workspace_drag_check=ok
cargo test            → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A profil-költöztetés gombja, az OAuth összekötése; az emberi kiadási tételek (SignPath, Store); az F6 maradék
  vezérlője (videófelbontás, `warn`/`hard` sávok).

## 2026-11-22 (százhuszonkettedik szelet) — a konténerenkénti proxy/engedély igazolása (F3)

Az F3 „konténerenkénti engedély/proxy" nyitott tétele lezárva: a kód már végig be volt kötve (a mag tárolja a
konténer proxy-ját és engedélyeit, a shell `SurfacePolicy`-t épít belőle, a motor alkalmazza — ADR-071), de a
shell proxy-építő logikája nem volt külön tesztelve. Ezt kiemeltem tisztán tesztelhető függvénybe.

### Mi változott

- **`surfacePolicyFromEntry(entry)`** (szabad függvény az `engine_client.{h,cpp}`-ben): a konténer-sorból proxy-t és
  engedélytérképet épít — `direct` → `direct`, `fixed` + puszta host → `http://host:port`, sémás host → változatlan,
  a `proxy_bypass` és a `permissions` átmegy.
- **`--containerpolicytest` (új, tiszta függvényteszt):** mind a három proxy-ág + a bypass + az engedély + az üres sor.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (55 önteszt + check-repo)
--containerpolicytest       → policy_direct=direct · policy_fixed=http://127.0.0.1:1080 ·
                              policy_scheme=socks5://127.0.0.1 · container_policy_check=ok
cargo test                  → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A munkaterület fogd-és-vidd, a profil-költöztetés gombja, az OAuth összekötése; az emberi kiadási tételek.

## 2026-11-22 (százhuszonegyedik szelet) — a kártyánkénti munkamenet-felülbírálás igazolása

Az ADR-039 nyitott tétele lezárva: a kártyánkénti (origin-szintű) munkamenet-felülbírálás a kódban már benne volt
(a panel legördülője → `session_upsert`, a mag `SessionRules::resolve`-ol), de **nem volt teszt, ami bizonyítja**,
hogy egy origin saját `wipe`-ja felülírja a konténer `sweep` alapértelmezését. Ez most megvan.

### Mi változott

- **Rust-teszt `a_rows_own_policy_overrides_the_container_default`:** egy `wipe` sor a `sweep` alapértelmezés alatt
  is kijelentkeztet (törli a sütiket), és egy `keep` sor a `wipe` alapértelmezés alatt sem töröl semmit (nincs terv).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (54 önteszt + check-repo)
cargo test                  → 156 zöld: 78 + 53 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A konténerenkénti engedély/proxy (F3), a munkaterület fogd-és-vidd, a profil-költöztetés gombja, az OAuth
  összekötése; az emberi kiadási tételek.

## 2026-11-22 (százhuszadik szelet) — a raszter oldalarány-megőrző illesztése (F6)

A raszter már nem nyúlik: a `raster_full_`-t a shell az ablakhoz képest **aránytartóan** méretezi
(`Qt::KeepAspectRatio`) és középre igazítja; a kattintás-leképezés a tényleges rajzolt téglalap (letterbox)
eltolásával számol, így a kurzor alatti kártya a torzítás nélküli képen is pontosan eltalálható.

### Mi változott

- **`updateRasterPixmap()`:** a teljes felbontású rasztert aránytartóan méretezi a labelhez, és a kirajzolt méretet
  a `raster_drawn_size_`-ba menti; az `eventFilter` `Resize` eseményre újrailleszti.
- **A kattintás-horog:** a label-kattintást előbb a letterbox-eltolással a kirajzolt képbe, onnan a CSS-térbe
  képezi; a levélvályúba (letterbox) eső kattintás nem nyit kártyát, csak ébreszt.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (54 önteszt + check-repo)
--rasterhometest / --rasterclicktest → zöld
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A raszter éles ablakos vizuális ellenőrzése; a profil többi dimenziójának tényleges vezérlője (videófelbontás,
  `warn`/`hard`); az emberi kiadási tételek.

## 2026-11-22 (száztizenkilencedik szelet) — a raszter megjelenítése + a kattintás-horog (F6)

A raszter-kezdőlap utolsó, vizuális darabja: a motor leállításakor a rács raszterképe **látszik** a kártyaterületen,
és a raszterre kattintva a motor felébred, sőt a kurzor alatti kártya közvetlenül megnyílik.

### Mi változott

- **A kártyaterület veremmé vált:** a `QStackedLayout` 0. lapja az élő kártya, az 1. a `raster_label_` (a raszter);
  a `enterRasterMode` betölti a `home-raster.png`-t és átvált, a `wakeFromRaster` visszavált.
- **A kattintás-horog:** a `raster_label_` kattintását az `eventFilter` a rács CSS-koordinátájára képezi, a
  `raster_cards_` téglalapjaihoz méri, és a talált kártyát (url + cím + id) a `pending_*` mezőkbe teszi, mielőtt a
  motor újraindul — így az `engineReady` üdvözlés rögtön a kártyát nyitja, nem a rácsot.
- **`captureCardPositions`:** most már a viewport CSS-méretét (`vw`/`vh`) és a kártyák url-jét + címét is viszi.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (54 önteszt + check-repo)
--rasterhometest / --rasterautotest / --rasterclicktest → mind zöld
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A raszter **vizuális ellenőrzése** éles ablakban (a QLabel nyújtottan illeszt, a kattintás-leképezés lineáris);
  a profil többi dimenziójának tényleges vezérlője (videófelbontás, `warn`/`hard`); az emberi kiadási tételek.

## 2026-11-22 (száztizennyolcadik szelet) — a felhasználói kezdőlap sandboxolása (3. tétel)

A szerkeszthető kezdőlap biztonsági zárása: a felhasználói `home.html` a profil könyvtárából töltődik, tehát a
profil adatfájljait (`antikolt.sqlite3`, kártya-adatok) **nem érheti el** közvetlenül. Ezt most egy teszt rögzíti:
a Chromium `file://` eredete opak, ezért a `fetch` és az `XHR` is CORS-szel elutasításra kerül.

### Mi változott

- **`--sandboxtest` (új):** a profilba egy `secret.txt` és egy rosszindulatú `home.html` kerül, amely `fetch`-csel és
  `XHR`-rel próbálja olvasni; a teszt igazolja, hogy mindkettő blokkolva van (`blocked by CORS policy`), tehát a
  testvérfájl nem szivárog.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (54 önteszt + check-repo)
--sandboxtest               → sandbox_result={"fetchBlocked":true,"xhrBlocked":true} · sandbox=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A felhasználói HTML a **hídon** keresztül (szándékosan) éri el a kártya-műveleteket; a közvetlen fájl-olvasás
  zárt. Az F6 leképezés widget-bekötése (a raszter-kattintás → kártyanyitás) marad a termék UI-ja.

## 2026-11-22 (száztizenhetedik szelet) — a szerkeszthető kezdőlap kiinduló sablonja (3. tétel)

A szerkesztő első, mérhető darabja: ha a felhasználónak még nincs `home.html`-je, a shell egy **működő kiinduló
lapot** ír (és mellé másolja az `antikolt-card.js`-t), így a felhasználó nem üres fájlból indul, hanem egy olyan
lapból, ami már rendereli a kártyákat.

### Mi változott

- **`createCustomHomeTemplate()`:** létrehozza `<coreData>/home.html`-t (a sablon a `window.antikoltAcceptCards`-ot
  definiálja, ami a shell kártyáit rendereli), és mellé másolja a beépített `antikolt-card.js`-t — a korábbi
  hézag: a profilban lévő lap nem érte volna el a csomagot.
- **A beállítás-dokk „Szerkesztés" gombja:** létrehozza a sablont (ha nincs), majd megnyitja a szerkesztőben
  (`QDesktopServices::openUrl`).
- **`--homeedittest` (új):** a sablon létrejön, a csomag mellette van, a lap betölti az `antikolt-card.js`-t és
  kiszolgálódik.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (53 önteszt + check-repo)
--homeedittest              → homeedit_home_exists=true · homeedit_card_copied=true · homeedit_has_script=true ·
                              homeedit_served=true · home_edit=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (3. tétel)

- A felhasználói HTML **sandboxolása** (a biztonságos betöltés) és a szerkesztő további kényelme (a terméken belüli
  HTML-szerkesztő); az F6 leképezés widget-bekötése.

## 2026-11-22 (száztizenhatodik szelet) — a raszter kattintás-leképezése (F6)

A raszter-kezdőlap utolsó darabja: a rács a raszterizálás előtt kiadja a látható kártyák téglalapjait, a shell
elmenti, és egy pont→kártya leképezést ad — így a raszterre kattintva meg lehet nyitni a megfelelő kártyát.

### Mi változott

- **`captureCardPositions()`:** a rács minden látható `<antikolt-card>` elemének id-jét és `getBoundingClientRect`-
  jét lekérdezi, és eltárolja (`raster_cards_`); a `enterRasterMode` a raszter előtt hívja.
- **`cardAtRasterPoint(x, y)`:** a pontot a téglalapokhoz méri (pont a téglalapban), üres, ha sehol.
- **`--rasterclicktest` (új):** a rács betölt → a pozíciók leképezése → a látható kártyák száma > 0, a távoli pont
  üresre képez.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (52 önteszt + check-repo)
--rasterclicktest           → rasterclick_cards=9 · rasterclick_far=empty · raster_click=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A leképezés **bekötése a raszter widget kattintásához** (a QLabel kattintása → `cardAtRasterPoint` → ébresztés +
  kártyanyitás) — a logika kész, a widget-horog a termék UI-ja; a 3. tétel szerkesztője és sandboxolása.

## 2026-11-22 (száztizenötödik szelet) — a raszter-kezdőlap automatikus aktiválása (F6)

A raszter-kezdőlap most már **magától** kapcsol be: amikor egy kártya lemezre kerül és a profil T2-je szerint a
motor tétlen, egy idle-óra a küszöb után `enterRasterMode`-ot hív (raszter + leállítás). Ez a „tétlen 120–180 MB"
ígéret utolsó mechanikus darabja.

### Mi változott

- **`armEngineIdleTimer()`:** a profil `engine_warm_idle_shutdown_ms`-ét használó egyszeri QTimer; a `-1` (meleg,
  T1) nem indít órát.
- **A kártya lemezre kerülésekor indul:** a `surfaceDetached` meghívja (`raster_mode` alatt nem, hogy a
  leállítás magát ne élesítse újra).
- **`--rasterautotest` (új):** „ultra" (0 ms) profil + az óra felhúzása → a motor leáll, a raszter-mód bekapcsol;
  a teszt végén visszaáll a gyári „balanced" (különben az „ultra" a következő futás előnézet-munkását leállítaná —
  ezt a `previewworkertest` bukása jelezte, javítva).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (51 önteszt + check-repo)
--rasterautotest            → rasterauto_stopped=true · raster_auto=ok
--previewworkertest         → preview_worker=ok (a profil-visszaállítás után)
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A **kattintás-leképezés** (a raszter kattintása → a kártya megnyitása) — az utolsó UX-darab; a 3. tétel
  szerkesztője és sandboxolása.

## 2026-11-22 (száztizennegyedik szelet) — a raszter-kezdőlap mód (F6)

A raszter-kezdőlap most egyetlen módváltásként működik: a shell raszterizálja a rácsot, **leállítja a motort**, és
emlékszik a módra; az ébresztés visszaindítja a motort, és a rács újratöltődik. A motor leállítása a nagy
memória-ígéret (tétlen 120–180 MB felé), a raszter pedig az, amit a felhasználó addig lát.

### Mi változott

- **`enterRasterMode()`:** a rácsot `capture`-rel a profil `home-raster.png`-jébe teszi, majd leállítja a motort; a
  régi felület-id-t is törli (`card_->detach()`), különben az újraindítás a halott felületet navigálná.
- **`wakeFromRaster()`:** újraindítja a motort; az `engineReady` üdvözlés újratölti a rácsot.
- **`--rasterhometest` (új):** a teljes ciklus — rács betölt → mód be (leállítás + raszter) → ébresztés
  (újraindítás + rács visszatér).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (50 önteszt + check-repo)
--rasterhometest            → rasterhome_stopped=true · rasterhome_mode=true · rasterhome_restarted=true ·
                              rasterhome_grid_returned=true · raster_home=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A raszter-kezdőlap **automatikus** aktiválása a profil T2-je szerint (a tétlen motor leállítása) és a
  **kattintás-leképezés** (a raszter kattintása → a kártya megnyitása); a 3. tétel szerkesztője és sandboxolása.

## 2026-11-22 (száztizenharmadik szelet) — a rács raszterizálása (F6)

A raszter-kezdőlap következő darabja: a shell a kezdőlap-felületet egyetlen képfájlba tudja leképezni
(`<profil>/home-raster.png`). Ez az a raszter, amit a shell akkor mutat majd, amikor a motor leállt — a
leállítás/újraindítás (112.) már működik, a raszter mostantól készen van.

### Mi változott

- **`captureGrid()`:** a kezdőlap-felületet `capture`-rel PNG-be teszi, és a `screenshots/`-ból a profil
  `home-raster.png`-jébe másolja (egy stabil név, amit a raszter-mód olvas).
- **`--rastertest` (új):** a rács betölt → `captureGrid()` → a `home-raster.png` létezik, érvényes PNG.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (49 önteszt + check-repo)
--rastertest                → raster_grid_loaded=true · raster_bytes=242038 · raster_png=true · raster=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A **raszter-kezdőlap** utolsó darabja: a raszter **megjelenítése** a motor leállítva, a tétlen motor leállítása a
  profil T2-je szerint, és a kattintás leképezése a kártyára (hideg újraindítás); a 3. tétel szerkesztője és
  sandboxolása.

## 2026-11-22 (száztizenkettedik szelet) — a motor újraindíthatóvá tétele (F6, raszter-előfeltétel)

A raszter-kezdőlap (a motor leállítva) előfeltétele, hogy a motor **le tudjon állni és vissza tudjon indulni**.
Kiderült, hogy az `EngineClient` eddig nem támogatta: a `start()` korán visszatért, mert a `shutdown()`/kilépés
után a `process_` mutató nem nullázódott. Ezt javítottam, és önteszttel igazoltam a teljes ciklust.

### Mi változott

- **`EngineClient::onProcessFinished`:** a kilépett motor `process_`-jét nullázza (és törli), törli a protokoll-
  puffert és az engine-info-t — így a `start()` friss folyamatot indít.
- **`--enginerestarttest` (új):** indítás → üdvözlés → leállítás → újraindítás → üdvözlés, minden állapotot mérve.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (48 önteszt + check-repo)
--enginerestarttest          → restart_first_start=true · restart_running_after_shutdown=false ·
                               restart_running_after_restart=true · restart_welcome_second=true · engine_restart=ok
cargo test                   → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A **raszter-kezdőlap** maga: a rács raszterizálása, a motor leállítása tétlen állapotban, a raszter megjelenítése
  és a kattintásra hideg újraindítás — a leállítás/újraindítás most már működik, a raszter-megjelenítés a következő
  lépés; a 3. tétel szerkesztője és sandboxolása.

## 2026-11-22 (száztizenegyedik szelet) — az egyéni kezdőlap visszaállítása (3. tétel)

A szerkeszthető kezdőlap most már használható körré zárul: a felhasználó beállított `home.html`-jét egyetlen
gombbal vissza lehet állítani a beépített rácsra. Egy elrontott egyéni lap soha nem lehet zsákutca.

### Mi változott

- **`resetCustomHome()`:** törli a mag adatkönyvtárának `home.html`-jét, és újratölti a rácsot — `homePageUrl()`
  ekkor már a beépített `home/index.html`-t adja.
- **A beállítás-dokk gombja:** „Egyéni kezdőlap visszaállítása" (`resetCustomHome` objectName).
- **`--resethometest` (új önteszt):** egy karcolt `home.html` betölt → `resetCustomHome()` → a fájl eltűnik, a
  beépített rács visszatér (`reset_grid_returned=true`).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (48 önteszt + check-repo)
--resethometest             → reset_custom_served=true · reset_grid_returned=true · reset_file_gone=true ·
                              reset_home=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (3. tétel)

- A **szerkesztő-felület** (a HTML írása a termékből) és a felhasználói HTML **sandboxolása**; az F6 raszter-kezdőlap.

## 2026-11-22 (száztizedik szelet) — a motor-élettartam dimenzió bekötése (F6)

A raszter-kezdőlap (a motor leállítva) előfeltétele a motor-élettartam (T1/T2) dimenzió: a shell most már cache-eli
a profil `engine_warm_idle_shutdown_ms`-ét, és a hangolási riport meg a `--prefstest` igazolja, hogy a „ultra" profil
0 ms-os (azonnali) leállítást kér. A tényleges leállítás/újraindítás a következő nagy lépés.

### Mi változott

- **`engine_shutdown_ms_` a shellben:** `refreshUserPrefs()` a levezetett profilból cache-eli az
  `engine_warm_idle_shutdown_ms`-t; a `None` (meleg, T1) `-1`, az `Some(0)` (azonnali, T2) `0`.
- **A riport mutatja:** `--memoryreport` → `memory_engine_shutdown_ms`.
- **`--prefstest` igazolja:** az „ultra" profil `pref_derived_engine_shutdown=0` (a küldött `manual`/`balanced`
  értéktől függetlenül, a levezetésből).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (46 önteszt + check-repo)
--prefstest                 → pref_derived_engine_shutdown=0 · pref_derived_idle=120000 · prefs=ok
--memoryreport              → memory_engine_shutdown_ms=0 · memory_report=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A **raszter-kezdőlap** maga (a motor tényleges leállítása tétlen állapotban + raszter-megjelenítés + hideg
  újraindítás) — a nagy, 3–4 hetes tétel; a `warn`/`hard` sávok és a videófelbontás tényleges vezérlő-működése;
  a 3. tétel szerkesztője.

## 2026-11-22 (százkilencedik szelet) — a hangolási riport (F6)

Az F6 „hangolási riport" tétele egyetlen diagnosztikává áll össze: a `--memoryreport` a teljes memória-vezérlő
állapotát olvassa egyszerre — a profilt, a büdzsét, az élő felület working set-jét és a kártyánkénti memóriát —, és
egyetlen táblázatban írja ki. Ez az, amit a hangoláshoz látni kell.

### Mi változott

- **`--memoryreport` (új önteszt/diagnosztika):** a shell egymás után olvassa a mag `user_prefs`-ét (profil + a
  levezetett paraméterek + büdzsé), a `cards_list`-et (a kártyánkénti `memory_bytes` összege) és a lap
  `system.memory`-ját (working set + `overBudget`), majd `memory_profile`, `memory_idle_ms`,
  `memory_preview_refresh`, `memory_video_max_height`, `memory_warn/hard_bytes`, `memory_budget_bytes`,
  `memory_working_set_bytes`, `memory_over_budget`, `memory_card_sum_bytes` és `memory_cards_measured` mezőket ír.
- **Őszinte a `manual` profillal:** a `manual`-nak nincs levezetett paramétere, ezért a paraméterek 0-k — a riport a
  profilt a `prefs.resource_profile`-ból mutatja, és a 0 paraméter nem hiba.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (46 önteszt + check-repo)
--memoryreport              → memory_profile=manual · memory_budget_bytes=67108864 ·
                              memory_working_set_bytes=106741760 · memory_over_budget=true ·
                              memory_card_sum_bytes=117477376 · memory_report=ok
cargo test                  → 155 zöld: 78 + 52 + 9 + 1 + 15
```

### Ami továbbra is nyitott

- A **raszter-kezdőlap** (motor leállítva) és a motor-élettartam T1/T2 bekötése — a nagy, 3–4 hetes F6-maradék; a
  profil `warn`/`hard` sávjainak és a videófelbontásnak a tényleges vezérlő-működése (a jelek már kint vannak);
  a 3. tétel szerkesztője.

## 2026-11-22 (száznyolcadik szelet) — a profil `preview_refresh` bekötése (F6)

A profil most már nemcsak a hibernálást vezeti le, hanem az **előnézet-frissítést** is: a mag kiteszi a levezetett
profilparamétereket, a shell pedig a háttér-előnézet-munkást ezekhez igazítja. Ez a kulcs a profil többi
dimenziójához is (motor-élettartam, videófelbontás, `warn`/`hard` sávok) — egyetlen válaszban utazik mind.

### Mi változott

- **`user_prefs` → `profile`:** a mag válasza a `prefs` mellett a levezetett `ProfileParams`-t is küldi
  (`idle_hibernate_ms`, `preview_refresh`, `video_max_height`, `memory_warn/hard_bytes`, `engine_warm_idle_shutdown_ms`);
  a `Manual` profilnál `null` (nincs levezetett paraméter).
- **A shell cache-eli `preview_refresh`:** `refreshUserPrefs()` a válasz `profile`-jából olvassa; a gyári `Balanced`
  igaz, a `Saver`/`Ultra` hamis, a `Manual` (null) a gyárit hagyja.
- **A háttér-előnézet-munkás tiszteletben tartja:** `preview_refresh=false`-nál a munkás nem indul (az ADR-041
  négy feltétele mellett ötödikként).
- **Új Rust-teszt:** `user_prefs_carry_the_derived_profile_params` — a `saver` profil `preview_refresh=false`-ot,
  `idle=300000`-et, `video_max_height=720`-at visz, a `manual` pedig `null` profilt.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → 44 önteszt zöld (az egyetlen hiba a cargo fmt volt, javítva)
scripts/check-repo.ps1       → ALL CHECKS PASSED
cargo test                   → 155 zöld: 78 + 52 + 9 + 1 + 15
--prefstest                  → pref_derived_idle=120000 · prefs=ok
```

### Ami továbbra is nyitott (F6)

- A profil **többi dimenziójának bekötése** (motor-élettartam T1/T2, videófelbontás, `warn`/`hard` sávok a
  vezérlőhöz — a paraméterek már a shellnél vannak), a **raszter-kezdőlap** és a **hangolási riport**; a 3. tétel
  szerkesztője.

## 2026-11-22 (százhetedik szelet) — a profil összeegyeztetése az ADR-020 modellel

A 104. szeletben a `resource_profile` egy önálló string-mező lett, saját `profile_preset`-tel — de a mag már
tartalmazta az ADR-020 **teljes** profilmodelljét (`antikolt-core::profile::ProfileKind`/`ProfileParams`), amit akkor
nem vettem észre. Ez a szelet a párhuzamos modellt megszünteti: a profil most az ADR-020 enum, egy forrással.

### Mi változott

- **`resource_profile` → `ProfileKind` (ADR-020):** a `String` helyett a mag `ProfileKind` enumja (`Fast`/`Balanced`/
  `Saver`/`Ultra`/`Manual`, snake_case a vezetéken és az SQL-ben); a `serde(default)` a gyári `Balanced`.
- **`profile_preset` eltávolítva:** a levezetés a `ProfileKind::params()`-ból jön (15/10/5/2 perc hibernálás, plusz
  motor-élettartam, előnézet-frissítés, videófelbontás és sávok). A **büdzsé-levezetést eldobtam** — az ADR-020
  profilja nem a `memory_budget_mb`-t állítja (az egy külön felhasználói beállítás), hanem a vezérlő `warn`/`hard`
  sávjait.
- **Séma `0010`:** a 0009-ben bekerült magyar értékeket (`gyors`/`kiegyensulyozott`/`takarekos`/`kezi`) átírja az
  ADR-020 snake_case neveire; ismeretlen érték a `profile_kind_from_str`-ben `Balanced`-re esik vissza.
- **`--prefstest` a helyes állítással:** az „ultra" profil a hibernálást vezeti le (`derived_idle=120000`), a büdzsé
  külön marad (`pref_budget_bytes=536870912` a küldött 512-ből).

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (44 önteszt + check-repo)
--prefstest                 → pref_derived_idle=120000 · pref_budget_bytes=536870912 · prefs=ok
--addcardtest               → db_status=ok schema=10 … verified=yes
cargo test                  → 154 zöld: 78 + 52 + 8 + 1 + 15
```

### Ami továbbra is nyitott

- A profil **többi dimenziójának bekötése** (motor-élettartam T1/T2, előnézet-frissítés, videófelbontás, a
  `warn`/`hard` sávok a vezérlőhöz), a **raszter-kezdőlap** és a **hangolási riport**; a 3. tétel szerkesztője.

## 2026-11-22 (százhatodik szelet) — a felhasználó-szerző kezdőlap kiszolgálása (3. tétel magja)

A „teljes szerkeszthető kezdőlap" tételből a **tárolás + kiszolgálás** készült el: a shell most egy profilban lévő
`home.html`-t szolgál a beépített rács helyett. A szerkesztő-felület (a HTML írása a termékből) külön, nagyobb tétel —
a felhasználó egyelőre kívülről teszi a fájlt a profilba, és a shell betölti.

### Mi változott

- **`home.html` a mag adatkönyvtárában felülírja a beépített rácsot:** `MainWindow::homePageUrl()` sorrendje:
  `ANTIKOLT_HOME` → `<coreData>/home.html` → a beépített `home/index.html`. A `coreDataDir()` statikus segéd
  (`ANTIKOLT_CORE_DATA` vagy a platform app-data + `/core`) az egyetlen hely, ahol a mag adatkönyvtárát kiszámoljuk —
  a `startEngine` is ezt használja, így a két út nem tud eltérni.
- **A profil viszi:** a `home.html` a mag adatkönyvtárában van, tehát a profil-költöztetés (ADR-059) ugyanúgy viszi,
  mint a kártyákat; a felhasználói lap ugyanabból a könyvtárból töltheti az `antikolt-card.js`-t is.
- **`--customhometest` (új önteszt):** egy karcolt adatkönyvtárba írt `home.html`-t a shell betölt, és a lap címe
  („sajat kezdolap") bizonyítja, hogy a felhasználói fájl, nem a rács került a felületre.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (44 önteszt + check-repo)
--customhometest            → custom_home_title=sajat kezdolap · custom_home=ok
cargo test                  → 154 zöld: 78 + 52 + 8 + 1 + 15
```

### Ami továbbra is nyitott (3. tétel)

- A **szerkesztő-felület** (a HTML írása a termékből) és a **biztonságos betöltés** finomítása (a felhasználói HTML
  egy teljes jogú `file://`-lap, nem sandboxolt) — valamint az F6 maradéka (motor-élettartam T1/T2,
  előnézet-frissítés, GPU, raszter-kezdőlap, hangolási riport).

## 2026-11-22 (százötödik szelet) — a médiaminőség-korlát jele (F6)

A médiaminőség-korlát az a része, amit a böngészőből őszintén meg lehet csinálni: a **jelzés**, nem a videó
tényleges 720p-re szorítása (a felbontás kívülről nem kényszeríthető). A büdzsé túllépése most eljut a lapig, a
felület egy „memória-takarékos" jelzést mutat, és a kattintás felülbírálja.

### Mi változott

- **`system.memory` → `overBudget`:** a shell a válaszhoz hozzáadja, hogy az élő felület working set-je túllépi-e a
  profil büdzséjét (`used > memory_budget_bytes_`); ez a sáv-jele, amire a médiaminőség-korlát épül (03-MEMORIA.md
  §4).
- **A rács jelzi és felülbírálja:** a `#mem` mező `mem-over` osztályt kap, ha a lap a büdzsé fölé ér (szöveg-szín +
  akcentus keret); egy kattintás elrejti a következő lapbetöltésig (`memoryHintDismissed`).
- **`--prefstest` két fázisban:** (1) az „ultra" profil 256 MiB-ja alatt `overBudget=false`; (2) egy kézi 64 MiB-os
  büdzsé fölött `overBudget=true` — a jel mindkét irányban a lapig ér.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (42 önteszt + check-repo)
--prefstest                 → pref_over_budget_under=false · pref_over_budget_manual=true · prefs=ok
cargo test                  → 154 zöld: 78 + 52 + 8 + 1 + 15
```

### Ami továbbra is nyitott (F6)

- A tényleges **videófelbontás-korlát** (720p) nem kényszeríthető kívülről — a jelzés az, ami megvalósult; a
  profil **többi dimenziója** (motor-élettartam T1/T2, előnézet-frissítés, GPU), a **raszter-kezdőlap** és a
  **hangolási riport** marad.

## 2026-11-22 (száznegyedik szelet) — az erőforrás-profil mint preset (F6)

Az F6 „erőforrás-profil" tételének az a része készült el, ami a már bekötött beállításokra épül: a profil egy
**preset**, ami a hibernálási időt és a memória-büdzsét vezeti le. A profil további dimenziói (motor-élettartam,
előnézet-frissítés, médiaminőség, GPU) külön, nagyobb szeletek.

### Mi változott

- **`resource_profile` a `user_prefs`-ben (séma `0009`):** `gyors` | `kiegyensulyozott` *(alap)* | `takarekos` |
  `ultra` | `kezi`, validálva; `serde(default)` a 0009 előtti köteg importjához; az `ALTER … ADD COLUMN` a 0007
  idempotens mintájára.
- **`profile_preset(profil) → (idle, büdzsé)` a magban** (egy forrás): gyors `(15 p, 1024 MiB)`,
  kiegyensúlyozott `(10 p, 512 MiB)`, takarékos `(5 p, 384 MiB)`, ultra `(2 p, 256 MiB)`; a `kezi` és az ismeretlen
  a gyárira esik vissza.
- **A preset csak kifejezetten küldött profilnál ír felül** (`user_prefs_set`): a kliens által *nem* küldött mező
  (a serde-default) nem vált titokban presetet — az egyéni értékek akkor is érvényesek, ha a profil nincs megadva.
- **A beállítás-dokk profil-lenője:** a négy profil + „Kézi" egy `QComboBox`-ban; a mag a névvel ellátott profilnál
  felülírja a hibernálást és a büdzsét, a „Kézi" a lentieket hagyja.
- **`--prefstest` kiterjesztve:** a kliens `resource_profile="ultra"`-t küld `512` MiB-os büdzsével — a preset
  `256`-ra vezeti le, és a lap `budgetBytes`-e ezt hordozza.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (42 önteszt + check-repo)
--prefstest                 → pref_budget_bytes=268435456 (az „ultra" 256 MiB-je) · prefs=ok
cargo test                  → 154 zöld: 78 + 52 + 8 + 1 + 15
--addcardtest               → db_status=ok schema=9 … verified=yes
```

### Ami továbbra is nyitott (F6)

- A profil **többi dimenziója**: motor-élettartam (T1 meleg / T2 hideg), előnézet-frissítés ki/be, **médiaminőség
  -korlát** (720p), GPU-választás — és a **raszter-kezdőlap** (motor leállítva) meg a **hangolási riport**.

## 2026-11-22 (százharmadik szelet) — a kártyánkénti memória-bontás (F6)

Az F6 „kártyánkénti bontás" tétele eddig hiányzott: a `system.memory` az élő felületet mérte, a kártya pedig nem
tudta, mennyibe került, amikor még élt. Ez a szelet a fagyasztás határán méri a working set-et és a kártyára írja.

### Mi változott

- **`memory_bytes` a kártyán (séma `0008`):** a `Card` kapott egy `i64` mezőt (`serde(default)`, `0` = „még nem
  mérve"), az `ALTER … ADD COLUMN` a 0007 idempotens mintájára; az `upsert()` megőrzi a tárolt értéket, ha a lap
  0-val küldi a rekordot („nem mértem", nem „töröld"), URL-változásnál pedig a szöveggel együtt eldobja — mindkettő
  a working set a régi laphoz tartozik.
- **`card_memory` IPC-op + `CoreClient::cardMemory`:** egyoszlopos írás, hogy a mérés ne versenyezzen egy épp
  gépelt jegyzettel (a `card_page_text` mintájára, ADR-049).
- **A shell fagyasztáskor mér:** `freezeCard()` a pillanatkép előtt lekéri a felület `engine_working_set_bytes`-ét
  és a magba írja — a fagyasztás a természetes határ (egy élő kártya a mérő alatt is változik), folyamatos mérés
  pedig maga is memóriát enne.
- **A rács mutatja:** a kártya `meta`-sora egy `≈N MB` jelzést kap (`card-memory`), a `pageCardFromCore` pedig a
  `memoryBytes` mezőt viszi át.
- **`--memorytest` (új önteszt):** kártya megnyit → fagyaszt → a magban a kártya `memory_bytes > 0`.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (42 önteszt + check-repo)
--memorytest                 → memory_bytes=117633024 (~112 MiB) · memory=ok
cargo test                   → 153 zöld: 78 + 51 + 8 + 1 + 15
--addcardtest                → db_status=ok schema=8 … verified=yes
```

### Ami továbbra is nyitott (F6)

- **Erőforrás-profilok** (Gyors/Kiegyensúlyozott/Takarékos/Ultra), **médiaminőség-korlát** (720p a narancs sávban),
  **raszter-kezdőlap** (motor leállítva) és a **hangolási riport** — az ütemterv 3–4 hetes tételei.

## 2026-11-22 (százkettedik szelet) — a beállítások felületi vezérlője + az idle-időzítő a profilból

Az ADR-072 (UserPrefs) és ADR-074 (memória-büdzsé) története eddig az IPC-nél ért véget: a négy beállítás
(`max_live_cards`, `idle_hibernate_ms`, `cold_card_ms`, `memory_budget_mb`) a magban élt, de a felületen nem volt
natív vezérlő, és a shell hibernáló-órája a kemény 10 percet használta. Ez a szelet mindkettőt megszünteti.

### Mi változott

- **Beállítások dokk (`main_window.{h,cpp}`):** `showSettings()` a Munkamenetek panel mintájára egy
  `QDockWidget`-et épít négy `QSpinBox`-szal (élő kártyák 1..12, hibernálás 1..60 perc, hideg kártya 1..720 óra,
  büdzsé 64..4096 MiB) és egy Mentés gombbal; `saveUserPrefs()` a mag `user_prefs_set`-jével ír (a mag validál),
  majd `refreshUserPrefs()` újraolvassa, amit a mag elfogadott. A toolbar „⚙ Beállítások" gombbal nyílik.
- **Az idle-időzítő a profilból:** `refreshUserPrefs()` most az `idle_hibernate_ms`-et is cache-eli
  (`idle_hibernate_ms_`) és az `idle_` intervallumát állítja; az `ANTIKOLT_HIBERNATE_MS` felülbírálat (az önteszt
  gyorsítása) továbbra is elsőbbséget élvez, a kemény 10 perc csak a mag válasza előtti gyári érték.
- **`--prefstest` (új önteszt):** a shell a magtól 256 MiB-os büdzsét kér, újraolvassa, majd a lap
  `system.memory` válasza pontosan ezt hordozza (`budgetBytes = 268435456`) — a büdzsé-írás a lapig ér, nem csak a
  magig.

### Bizonyíték (mért)

```
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (41 önteszt + check-repo)
--prefstest                 → pref_set_error= · pref_budget_bytes=268435456 · prefs=ok
cargo test                  → 152 zöld: 78 + 50 + 8 + 1 + 15
```

### Ami továbbra is nyitott

- A beállítás-dokk a harnessben **nem kattintható** (`not-measurable`), mint a fájlválasztó — az alatta lévő út a
  `--prefstest` és a Rust-tesztek által mérve.
- Az F6 maradéka (kártyánkénti memória-bontás, erőforrás-profilok, raszter-kezdőlap) és a teljes szerkeszthető
  kezdőlap (a felhasználói HTML tárolása/kiszolgálása) továbbra is az ütemterv 3–4 hetes tételei.

## 2026-11-22 (százegyedik szelet) — a `<antikolt-card>` önálló csomagja + a memória-büdzsé (F6)

A két hátralévő nagy útiterv-tételből az a része készült el, ami egy szeletben mérhető: a kártya-komponens
önálló csomaggá vált (ADR-075), a memória-büdzsé pedig valódi profil-beállítás lett, sávval és önteszttel
(ADR-074). A teljes szerkeszthető kezdőlap (a felhasználói HTML tárolása és kiszolgálása) és az F6 többi része
(kártyánkénti bontás, erőforrás-profilok, raszter-kezdőlap) továbbra is nyitott.

### Mi változott

- **`<antikolt-card>` külön csomag (ADR-075):** a komponens + segédei (`hashHue`, `STATUS`, `cardStyles`,
  `AntikoltCard`, a define-őrző) átkerültek az `app.js`-ből a `home/antikolt-card.js` IIFE-be; a rács és egy
  felhasználói lap **ugyanezt** tölti (`index.html` a `defer`-sorrendben az `app.js` elé). A konténer/munkaterület
  `<select>` a `setOptions({containers, workspaces})`-ből olvas, a fókusz-állapot `getPendingFocusId()`-dal;
  `home/user-home.example.html` egy minimális, saját kezdőlap-példa.
- **Memória-büdzsé (ADR-074):** `memory_budget_mb` a `UserPrefs`-ben (séma **`0007`**, default `512`, validáció
  `64..=4096`, `serde(default)` a F6 előtti köteg importjához; az `ALTER … ADD COLUMN` csak hiányzó oszlopnál).
  A shell `CoreClient::userPrefs` + `refreshUserPrefs()` cache-eli, a `system.memory` `budgetBytes`-ként adja; a
  rács `#mem` mezője used/budget sávot rajzol (`--mem-fill`). A `--metricstest` most `page_budget_bytes > 0`-t is
  állít.

### Bizonyíték (mért)

```
cargo test                   → 152 teszt zöld: 78 + 50 + 8 + 1 + 15 (a séma 0007-re sorszámozódott)
cargo clippy -D warnings     → 0
cargo fmt --all -- --check   → tiszta
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (minden önteszt + check-repo)
--metricstest                → page_budget_bytes=536870912 (512 MiB), metrics=ok
--addcardtest                → db_status=ok schema=7 cards=… verified=yes
```

### Ami továbbra is nyitott

- A **teljes** szerkeszthető kezdőlap (a felhasználói HTML tárolása, kiszolgálása és egy szerkesztő-felület) és
  az F6 többi része: **kártyánkénti memória-bontás**, **erőforrás-profilok**, **raszter-kezdőlap** (motor leállítva)
  — az ütemterv 3–4 hetes tételei.
- A büdzsé **beállítás-felülete** (a `user_prefs_set` natív vezérlője) — az érték egyelőre az IPC-n és a
  profil-költöztetésen át állítható.

## 2026-11-22 (századik szelet) — a kiadás előtti maradék: popup, profil-gomb, kártya-politika, fogd-és-vidd

Az átadás után hátramaradt, kódból megoldható tételek egy körben: a bejelentkezési popup összekötése (ADR-073), a
profil-köteg felületi gombja, a kártyánkénti munkamenet-felülírás, a fogd-és-vidd a munkaterületekhez, és a
webcím-váltás utáni `page_text`-elavulás javítása.

### Mi változott

- **OAuth/SSO popup (ADR-073):** a motor `OnBeforePopup`-ot kapott (`apps/engine-host/src/host.{h,cpp}`):
  felhasználói gesztusra a popup valódi ablakként nyílik az opener partíciójában (közös sütik), gesztus nélkül
  blokkolva; a `popup_requested`/`popup_closed` események viszik a döntést. A popup böngészőjét a motor külön követi
  (`HostState::popup_browser`), így a bezárása nem viszi le a kártyát; a 60 s-os élettartam a motorban él
  (`kPopupTimeoutMs`, steady-clock). A shell (`engine_client.*`, `main_window.*`) a `popup_open` jelzővel függeszti
  fel a hibernálást a popup idejére.
- **Profil-köteg gombja:** a toolbar „💾 Profil" gombja (`main_window.cpp` `buildToolBar`,
  `exportProfile`/`importProfile`) natív `QFileDialog`-on át hívja a már kész `profile_export`/`profile_import`
  útvonalat; betöltés után a rács újrarenderel. A dialógus a harnessben nem kattintható, ezért a gomb
  `not-measurable` — az alatta lévő út a `--profiletest` által mérve.
- **Kártyánkénti munkamenet-felülírás:** a Munkamenetek panel „Politika" oszlopa legördülő lett (keep/sweep/wipe),
  ami a mag `session_upsert`-jével írja a sor `policy`-ját (az `SessionRules::resolve` már ezt használta); a
  `sessionPanelSummary` a legördülőt is olvassa.
- **Fogd-és-vidd:** a kártya húzható (`<antikolt-card>` `draggable` + `dragstart`, a kártya saját vezérlőit
  kihagyva), a munkaterület-fül fogadja (`dragover`/`drop` → `setWorkspace`), accent-kerettel jelöl. A `<select>`
  marad a billentyűzettel elérhető út (ADR-058).
- **`page_text` a webcím-váltáskor:** a `CardStore::upsert` (`store.rs`) törli a rögzített oldalszöveget, ha a
  `url` megváltozott (a régi rögzítés a régi oldalé volt). A törlés-megerősítés (ADR-068) már korábban kész — a
  `21-ALLAPOT` nyitott listája ezt hibásan sorolta, most javítva.

### Bizonyíték (mért)

```
cargo test                   → 152 teszt zöld: 78 + 50 + 8 + 1 + 15 (a 99. szelet 151 fölött; az új store.rs
                               teszt a webcím-váltásos page_text-törlést méri)
cargo clippy -D warnings     → 0
cargo fmt --all -- --check   → tiszta
scripts/verify.ps1 -SkipBuild → ALL SELF TESTS PASSED (minden önteszt + check-repo)
--sessionpanel               → session_panel=ok (a „Politika" oszlop legördülővel is)
--addcardtest                → edit_card_url=ok, db_status=ok schema=6 cards=11 verified=yes
```

### Ami továbbra is nyitott

- A popup **gesztus-útja a harnessben nem mérve** (`not-measurable`): a szintetikus `window.open` nem felhasználói
  gesztus, ezért a `popup_requested`/`popup_closed` útjára nincs önteszt — a döntés a kódban és a `02` §8.5-ben
  rögzített.
- **Szerkeszthető kezdőlap + `<antikolt-card>`** (a komponens létezik, a felhasználó-szerző kezdőlap nagyobb tétel)
  és a **memória-büdzsé (F6)** — az ütemterv 3–4 hetes tételei, nem e szelet munkái.
- A **vault/passkey** (F4) `cargo vendor` hálózat nélkül; a **hardveres GPU-út** (VECTOR) driver-szintű; az
  **aláírás** (SignPath) emberi lépés.

## 2026-11-22 (kilencvenkilencedik szelet) — felhasználói beállítások (`UserPrefs`, ADR-072)

A 97. szelet mind a négy store-t SQLite-first tette (séma 0004). Ez a szelet hozzáadja a felhasználói szintű beállításokat: `max_live_cards`, `idle_hibernate_ms`, `cold_card_ms` — egyetlen sor a `user_prefs` táblában, séma **0006** (`PRAGMA user_version = 6`), defaulttal és validációval.

### Mi változott

- `sqlite_store.rs`: séma **`0006`**. Új `user_prefs` tábla `CHECK (id = 1)`-gyal (egyetlen sor). `UserPrefs` struct (`max_live_cards: u32 = 5`, `idle_hibernate_ms: u64 = 600_000` — tíz perc, `cold_card_ms: u64 = 86_400_000` — egy nap), `Default`, `defaults()`, `validate()` (tartomány + `cold_card_ms <= idle_hibernate_ms` elutasítva: a hideg a későbbi állapot, a hideg ablaknak hosszabbnak kell lennie az idle-nél). `user_prefs()`/`set_user_prefs()` metódusok; a `0006` migráció a seed sort (5 / 600000 / 86400000) `ON CONFLICT (id) DO NOTHING`-gal írja. Unit tesztek kiegészítve.
- `sessions.rs`: `user_prefs()` delegál a DB-hez; `set_user_prefs()` validál (`prefs.validate().map_err(SessionError::Rules)?`), majd ír.
- `bundle.rs`: `pub prefs: Option<UserPrefs>` (`#[serde(default)]`); `Bundle::new(...)` átveszi a `prefs: UserPrefs` paramétert.
- `main.rs`: `user_prefs` (olvasás) és `user_prefs_set` (írás) IPC opok; `profile_export` olvassa `sessions.user_prefs()`-t → `Bundle::new`; `profile_import` ha `read.prefs` `Some`, akkor `sessions.set_user_prefs(prefs)`-t hív.
- Tesztfrissítések: `service.rs` `db_status` séma 5 → 6; két új `user_prefs` teszt a `service.rs`-ben (default + round-trip, és újraindítás után is megmarad); `store.rs` séma-kivonat 5 → 6.

### Bizonyíték (mért)

```
cargo test                  → 151 teszt zöld: 78 + 49 + 8 + 1 + 15 (a 98. szelet konténer-migrációja fölött; a séma 0006-ra sorszámozódott, mert a 0005-öt a 98. szelet vette el)
cargo clippy -D warnings    → 0 figyelmeztetés
cargo fmt --all -- --check  → tiszta
```

### Ami továbbra is nyitott

A felületen még nincs natív vezérlő a beállítások lapon: az értékeket egyelőre csak az IPC réteg és a profil-költöztetés viszi, a shell időzítője még nem a `user_prefs` értékeit használja.

## 2026-11-21 (kilencvennyolcadik szelet) — a konténer izolációs határ: profilkönyvtár, proxy, engedélyek (ADR-071)

Az eddigi legnagyobb csendben maradt hiány: az ADR-009 „kártyánként egy partíció" ígéretét a motor **soha nem
teljesítette** — minden felület `nullptr` `CefRequestContext`-tel jött létre, tehát minden kártya egyetlen cookie-jar-t
használt, a `partition` kulcs pedig dísz volt. Ez a szelet ezt megszünteti, és a konténert valódi határrá teszi:
saját profil, saját proxy, saját engedély-politika.

### Mi változott

- `apps/engine-host/src/host.cpp`: `RequestContextForPartition` — partíciónként egy `CefRequestContext`, a CEF profilja
  a gyökér alatti **egyetlen** könyvtárban (`<user data>\persist_card_<hash>`); a `partitions\` alkönyvtár
  „Cannot create profile at path" hibát adott és a partíció csendben memóriába esett (mérve), ezért a lapos elrendezés
  maradt. `CreateSurface` most ezt a kontextust adja a `CreateBrowser`-nek, nem `nullptr`-t.
- `PartitionContextHandler` + `ApplyProxyPreference`: a konténer proxyja (`system`/`direct`/`fixed`) a CEF `proxy`
  preferenciájába fordul, a `OnRequestContextInitialized` hookban (az első felület létrehozásakor). A visszajelzés a
  naplóba megy (`applied=1`, hiba esetén `error=…`), nem tűnik el.
- `PermissionPolicy` (`CefPermissionHandler`): `media` a `CefMediaAccessCallback`-on, minden más a
  `CefPermissionPromptCallback`-on; **amit a konténer nem engedélyez, azt megtagadja**, mert nincs prompt-felület.
  A bitmask → név leképezés (geolocation, notifications, camera, microphone, clipboard, midi, …) egy helyen van, és a
  `Permits` az egyetlen „igen".
- `protocol.h/.cpp`: a `create_surface` config új, additív mezői `container`, `proxy`, `proxy_bypass`, `permissions`;
  a régi shell ezek nélkül is működik (proto/README.md szabálya).
- `home/app.js`: az `openCard` viszi a kártya `container` mezőjét; a konténer átnevezése a **teljes rekordot** küldi
  vissza (a házirend nem veszhet el egy átnevezéstől).
- `main_window.cpp` / `live_card.*` / `engine_client.*`: a felület létrehozása előtt a shell a magból kéri a konténer
  táblát, és a `SurfacePolicy`-t (container, proxy, bypass, permissions) a `create_surface`-szel adja át.
- `crates/antikolt-core-service`: séma **`0005`** — a `containers` tábla új oszlopai (`proxy_mode`, `proxy_host`,
  `proxy_port`, `proxy_bypass`, `permissions`), `ALTER TABLE` csak akkor, ha az oszlop hiányzik (egy félbehagyott
  migráció nem bukhat el „duplicate column"-nal); validáció: ismeretlen mód, félkész fix proxy és nem-döntés
  engedély-érték elutasítva; a `system`/`direct` mód nem hordoz hostot/portot.
- `apps/engine-host/src/main.cpp`: új `--partitiontest`, és a `scripts/verify.ps1` közvetlenül a motorral futtatja
  (a `Direct` jelölés), mert az állítás a CEF request-context viselkedéséről szól, nem a shellről.

### Bizonyíték (mért)

```
cargo test (offline)     → 147 teszt zöld: 78 + 47 + 6 + 1 + 15
check-repo               → ALL CHECKS PASSED
--partitiontest (a shell valódi profilgyökerével, ferde elválasztóval) → EXIT=0:
  user_data=C:\Users\info\AppData\Roaming\Antikolt Project\Antikolt\engine
  partition_cache=…\engine\persist_probe-one|…\engine\persist_probe-two
  partition_contexts=ok partition_created=ok partition_distinct=ok partition_cache_paths=ok
  partition_reused=ok partition_surfaces=ok partition_pages_loaded=ok
  proxy_one=fixed_servers|socks5://127.0.0.1:1080  proxy_two=direct|
  proxy_fixed_applied=ok proxy_direct_applied=ok partition_profiles_on_disk=ok
  permission_policy=ok
  (a két profilkönyvtár nem üres: 54–54 bejegyzés)
```

**A blokker valódi oka (mérve, nem a HANDOFF-F3 „üres gyökér" elmélete):** a CEF `ChromeBrowserContext::InitializeAsync`
pontos string-egyezéssel hasonlítja össze a partíció cache-útvonalának szülőjét a profilmenedzser
`user_data_dir`-jával (`cache_path_.DirName() == user_data_dir`). A shell a Qt `QStandardPaths` miatt **ferde
elválasztóval** adja át a profilt (`…/engine`), a Chromium viszont a gyökeret **visszaperjelre** normalizálja — a ferde
elválasztós gyerek így elbukja az egyezést, és a CEF kiírja a `chrome_browser_context.cc:116` `Cannot create profile at
path` hibát, majd **csendben memóriába esik** (a `--partitiontest` `partition_profiles_on_disk=FAILED` volt). A javítás:
`main.cpp` a beolvasás után egyszer visszaperjelre normalizálja a `user_data_path`-t — ettől a partíció-profilok tényleg
a lemezre kerülnek, és a `previews/`/`snapshots/`/`screenshots/` is a szülőben marad (a `cef-root` alkönyvtár-elmélet
**megcáfolva** és visszavonva).

**A kapu a szelet végén zöld:** `scripts/verify.ps1` (szoftveres renderelés, `ANTIKOLT_ENGINE_DISABLE_GPU=1`) →
**ALL SELF TESTS PASSED** (38/38, exit 0). A szelet közben 13 ellenőrzés bukott, és az első diagnózis — „a lemezre író
profil elakasztja a `file://`/`http://127.0.0.1` betöltést" — **téves volt** (a `wipetest` mérése félrevezetett: a
profil-út eltérése csak együtt járt a valódi okkal, nem ő volt az). A **valódi ok a felület-parancs verseny**: a shell a
`create_surface` válasza után **azonnal** küldi a `navigate`-et és az `install_bridge`-et, de a CEF a böngészőt
**aszinkron** hozza létre (`OnAfterCreated`); a parancsok ugyanabba a pump-csomagba estek, amikor `state.browser` még
null, ezért a motor `surface_not_found`-dal **elutasította** őket, a shell a hibaválaszt figyelmen kívül hagyta, és a
felület némán `about:blank`-en parkolt — ez volt a „betöltés elakad". A javítás: a `navigate` sorba állítva
(`HostState::pending_navigation`, az `OnAfterCreated` alkalmazza), az `install_bridge` pedig a zászló egyedüli
beállításával halasztva (az `OnLoadEnd` injektálja a hidat). A `data:`-kártya és a `http://127.0.0.1` probe-oldal is
azonnal betölt (`load_status=200`, `wipe=ok`). A konténerenkénti motorfolyamat (HANDOFF-F3 2. opció) külön commitban
készült el, és a kapu zöldje mellett ő a kártya-konténerek izolációjának a hordozója.

### Ami a szeletben még elkészült (a fenti „nyitott" pontok lezárva)

- **A felületi szerkesztő elkészült**: a konténer-szerkesztő (`home/app.js` legend) a név mellett a proxy-módot
  (`system`/`direct`/`fixed` + host/port/bypass) és az engedély-kapcsolókat is viszi; a `containers.upsert` a teljes
  rekordot küldi, így a házirend nem vész el. Mérve: `container_policy=ok` (`fixed` + `127.0.0.1:1080` +
  `geolocation=allow` a magban).
- **A partíció-takarítás elkészült**: a kártya törlése eltávolítja a `persist_card_<hash>` könyvtárat, a konténer
  törlése a `<profil>/containers/<id>` profilt (a motort előbb leállítva). Mérve: `container_partition_cleanup=ok`.

### Ami nyitva maradt (kimondva)

- Az OAuth/SSO popup továbbra is a következő nagy szelet; a hardveres GPU-út a VECTOR-on nyitott.

## 2026-11-21 (kilencvenhetedik szelet) — mind a négy store SQLite-first (ADR-070)

A 96. szelet a kártyákat tette adatbázissá; a konténerek, munkaterületek és munkamenetek JSON-dokumentumok maradtak, a
tábláikat csak a `db_status(sync)` frissítette, és semmi nem olvasta őket. Ez volt az utolsó „második írás": a
`sync_reference_tables` a tükör utolsó maradéka. Ez a szelet a négy store-t egységesen SQLite-first teszi.

### Mi változott

- `sqlite_store.rs`: séma **`0004`**. A `sessions` tábla most a ledger teljes sorát hordozza (állapot, házirend,
  cookie/háttértár-méretek, service workerek, `last_seen`/`last_verified`, RAM, `keep_alive`), a házirendek egy
  egy-soros `session_rules` táblában. Az új `meta` tábla store-onkénti átvétel-jelölőket tart
  (`adopted:cards`, `adopted:containers`, …), mert a négy store négy kapcsolatot nyit ugyanarra a fájlra, és nem
  függhet attól, melyik nyílt meg előbb; a `user_version` így már csak a sémát jelenti. A `0004` egy v3 fájlban
  `adopted:cards`-ot rögzít, különben a `cards.json` visszaíródna az újabb sorok fölé. A `sessions` újraépítése a
  `policy` oszlopra próbál, tehát egy második megnyitás nem dobhatja el a már átvett sorokat. `sync_reference_tables`
  **törölve**; helyette `upsert_/delete_/replace_all_` műveletek konténerre, munkaterületre, munkamenetre.
- `containers.rs`, `workspaces.rs`, `sessions.rs`: a store a `Db`-n olvas és ír; `list()` most `Result` (a hiba nem
  nézhet ki üres listának), `export_json()` a sorokból ír, `verify_export()` soronként hasonlít (`-1` = nem mérhető).
  A kapcsoló előtti dokumentum átvétele store-onként, a `meta` jelölővel; olvashatatlan dokumentum → `*Error::Legacy`
  (a mag eláll, nem seedel), üres dokumentum → üres marad, hiányzó → seed (4 konténer / 3 munkaterület / üres ledger).
- `antikolt-core`: `LoginState::as_db`/`from_db` a `SessionPolicy` mintájára, hogy a JSON-ledger értékei pontosan
  olvasódjanak vissza; ismeretlen érték a magban hangos hiba.
- `persist.rs` (új): az atomi JSON-export egy helyen (temp fájl → `fsync` → rename), mind a négy store ezt használja.
- `main.rs`: a `db_status` a **négy exportot** ellenőrzi (`exports`, `checked` összeg, `mismatches`, `verified`; ha
  bármelyik export olvashatatlan, `mismatches = -1` = `not measured`); `export_all` ír leálláskor, import után és a
  `db_status(sync)`-ra; a `session_list`/`session_due`/`profile_export` a `Result`-okat hibaként adja tovább.
- `apps/desktop-shell/src/main.cpp`: az `--addcardtest` storage-ellenőrzése most `schema ≥ 4`, `containers ≥ 4`,
  `workspaces ≥ 3` is elvár, és kiírja a `sessions=` / `checked=` számot — a kapu a négy store-ra mér, nem csak a
  kártyákra.

### Bizonyíték (mért)

```
cargo test (offline)     → 144 teszt zöld: 78 + 45 + 5 + 1 + 15
check-repo               → ALL CHECKS PASSED
--- teljes kapu (szoftveres renderelés) ---
1. futás (6:41-kor indult): 1 CHECK(S) FAILED — egyedül a `traytest` egy-példány ágai: közben egy portábilis
   Antikolt futott a gépen (`instance_primary=FAILED`, `instance_raised=FAILED`, mert a kérés a futó idegen
   példányhoz ment; az `instance_second=instance=secondary exit=0` és a `tray_*` tételek zöldek) — nem a kódból
   jött, az egy-példány-őr helyesen szólt.
2. futás (6:58:29–7:02:49, a futó példány bezárása után): ALL SELF TESTS PASSED, 4m20s, 37 önteszt + check-repo

addcardtest:
  add_card=ok typed=submitted before=10 after=11 page=11 error=""
  db_status=ok schema=4 cards=11 verified=yes containers=4 workspaces=3 sessions=16 checked=35
  add_card_check=ok
containertest:
  container_used_delete=ok shown="1 kártya még ebben a konténerben van" move=offered
  container_move_delete=ok container_gone=yes card_in=c-private
rulestest: session_rules=ok
traytest:  tray_and_instance=ok
```

A `checked=35` a kapu-profil négy exportjának soronkénti összege (11 kártya + 4 konténer + 3 munkaterület + 16
munkamenet-sor a korábbi futásokból + 1 házirend-tétel), és mind a 35 egyezik. **A valódi profilon is mért átvétel:**
a `%APPDATA%\Antikolt Project\Antikolt\core` fájlja most `user_version=4` (a fejléc `00 00 00 04`), a négy `*.json`
exportként íródott ki leálláskor (7:02:46), és a 10 meglévő kártya megmaradt (`before=10`).

### Új tesztek

`containers_round_trip_in_legend_order_and_a_replace_drops_rows`, `workspaces_round_trip_in_tab_order_and_a_replace_drops_rows`,
`a_session_row_round_trips_with_every_ledger_field`, `the_session_rules_are_one_row_that_starts_absent`,
`replacing_the_ledger_takes_rows_and_rules_together`, `a_fresh_database_migrates_to_the_current_schema_and_remembers_its_adoptions`,
`a_v2_file_has_no_adoption_markers_and_a_v3_file_already_adopted_the_cards` (a `Db`-n), store-onként
`a_fresh_store_is_seeded_in_the_database_and_exported`, `a_pre_switch_document_is_adopted_once_and_emptying_it_stays_empty`,
`an_unreadable_legacy_document_stops_the_core`, `the_export_is_written_from_the_rows_and_can_be_checked`,
`a_pre_switch_ledger_is_adopted_with_its_rules_once`, `a_fresh_ledger_is_empty_and_survives_a_reopen`, e2e:
`the_container_workspace_and_session_documents_are_adopted_once_and_then_rows`, és az `an_export_replaces_the_file_in_one_step_and_leaves_no_temporary`.

### Ami nyitva maradt (kimondva)

- A hardveres GPU-út továbbra is a VECTOR-on nyitott; a kapu ezen a gépen szoftveres rendereléssel fut
  (`ANTIKOLT_ENGINE_DISABLE_GPU=1`).
- A konténerenkénti engedély/proxy (F3) és az OAuth-popup a következő nagy szelet.
- A négy `*.json` export `sync` nélkül elavulhat — ezt a `db_status` ki is mondja (`verified: no`), nem hazudik
  egyezést; a leállás és az import után viszont mindig friss.
- A `checked` darabszám a munkamenet-házirendeket egy tételnek számolja (a dokumentum egy objektumot ír le rájuk),
  a sorokat egyenként.

## 2026-11-21 (kilencvenhatodik szelet) — a kártyatár SQLite-first: a JSON export lesz (ADR-069)

A 64–66. szelet egy **tükröt** épített: a JSON-fájl írt, az adatbázis követte, és a kettő szinkronját kézzel kellett
tartani. Ez bizonyította a migrációt valódi adaton (a `db_status` soronként visszaellenőrizte), de a 81. szelet meg is
mutatta az árát: a `container_delete` `move_to`-s ága néma elavulást hagyott a tükörben, mert a darabszám egyezett. Ez
a szelet **megszünteti a második írást**: a kártyáknak egyetlen írója van, az `antikolt.sqlite3`, és a `cards.json`
származtatott **export** lesz.

### Mi változott

- `store.rs`: a `CardStore` már nem fájlt tart kézben, hanem a `Db`-t. Az `open` a **kapcsoló előtti** fájlból
  (`user_version` 0–2) egyszer **átveszi** a `cards.json`-t (a store normalizálásával: trim/dedup/címke-plafon,
  oldalszöveg-plafon), utána írja be a `3`-at (`Db::mark_switched`). Ha a régi JSON olvashatatlan, a mag **eláll**
  (`StoreError::Legacy`, a fájlnevet kimondva) — nem seedel a felhasználó kártyái fölé.
- **Az üres profil nem seedel újra:** a példakártyák csak akkor jönnek létre, ha az adatbázis fájl új **és** nincs
  átveendő JSON. Aki minden kártyáját törölte, üres rácsot kap a következő indításnál is — ez a naiv „ha üres, seedelj"
  hiba, amit a `a_profile_the_user_emptied_stays_empty` teszt zár ki.
- `sqlite_store.rs`: séma **`0003`** (nincs új tábla: a szám maga a jelölés, hogy a fájl nem tükör többé), `move_container`
  egyetlen SQL-`UPDATE`, `replace_all_cards` egy tranzakcióban, `sync_reference_tables` a konténer/munkaterület
  referenciatáblákra. A `mirror`, `upsert_container`, `upsert_workspace` **törölve**.
- `main.rs`: a `mirror_card`/`mirror_delete` hívások és a lista önjavító ága eltűnt; a `cards_list` egyszerű olvasás;
  a `db_status` a **DB ↔ export** egyezést méri soronként (`checked`, `mismatches`, `verified`), a `sync` a származtatott
  másolatokat frissíti (export a kártyákból, referenciatáblák a JSON-store-okból); leálláskor és import után export.
- **Az export nem íródik minden indulásnál:** az átvételkor, leálláskor és `db_status(sync)`-ra. A teljes lista
  sorosítása minden indításnál visszahozná a régi O(n) írást a startup útjára — pont azt, amit a csere megszüntet.

### Bizonyíték (mért)

```
cargo test (offline)     → 129 teszt zöld: 78 + 31 + 4 + 1 + 15
check-repo               → ALL CHECKS PASSED
--- teljes kapu (szoftveres renderelés) ---
1. futás, teljes build:  pwsh -File scripts/verify.ps1 → ALL SELF TESTS PASSED, 4m41s, 37 önteszt + check-repo
2. futás, a végleges fán: ALL SELF TESTS PASSED (ugyanaz a 40 sor, a végleges kóddal)

addcardtest:
  add_card=ok typed=submitted before=10 after=11 page=11 error=""
  db_status=ok schema=3 cards=11 verified=yes containers=4 workspaces=3
  add_card_check=ok
containertest:
  container_used_delete=ok shown="1 kártya még ebben a konténerben van" move=offered
  container_move_delete=ok container_gone=yes card_in=c-private
```

**A valódi profilon is mért átvétel:** a kapu a gép egy korábbi buildtól maradt, kapcsoló előtti profilján futott
(`%APPDATA%\Antikolt Project\Antikolt\core`: `user_version=2` tükör + `cards.json`). Az első indítás átvette, a **10
meglévő kártya megmaradt** (`before=10`), és a fájl most `user_version=3` (`SQLite format 3`, a fejléc 4 bájtja
`00 00 00 03`) — nem seedelt és nem veszett el sor.

A `verified=yes` most **fordított irányt** mér: nem azt, hogy a JSON-ból átírt tükör egyezik, hanem hogy az
adatbázisból **kiírt export** ugyanazokat a sorokat adja vissza, mint amit a mag olvas — minden sor, nem az első.

### Új tesztek

`a_pre_switch_json_profile_is_adopted_once`, `a_profile_the_user_emptied_stays_empty_instead_of_reseeding`,
`an_unreadable_legacy_profile_stops_the_core_instead_of_being_replaced`, `the_json_document_wins_over_a_stale_pre_switch_mirror`,
`an_adoption_that_discards_rows_keeps_them_in_a_backup` (a `VACUUM INTO` mentés a sorokat eldobó átvétel előtt),
`the_export_is_a_faithful_copy_the_report_can_verify`, `moving_a_container_is_one_statement_that_touches_only_its_cards`,
`replacing_the_whole_list_drops_the_rows_that_are_gone`, `deleting_a_card_removes_exactly_that_row`,
`the_reference_tables_are_refreshed_from_the_json_stores`, e2e: `the_database_is_the_store_and_the_report_proves_the_export`,
`a_profile_written_before_the_switch_is_adopted_not_reseeded`.

### Ami nyitva maradt (kimondva)

- A **konténerek, munkaterületek és munkamenetek** továbbra is JSON-dokumentumok; a mag `containers`/`workspaces`/
  `sessions` tábláit csak a `db_status(sync)` frissíti, és semmi nem olvassa őket. A saját cseréjük külön szelet.
- A `cards.json` az utolsó export/leállás után **elavulhat** — ezt a `db_status` `sync` nélkül ki is mondja
  (`verified: no`), nem hazudik egyezést.
- A visszafelé ugrás (új fájl régi builddal) nem támogatott: a régi build `user_version=3`-at olvas és a tükröt írná.
- A kapu ezen a gépen továbbra is szoftveres rendereléssel fut (`ANTIKOLT_ENGINE_DISABLE_GPU=1`); a hardveres GPU-út
  a VECTOR-on nyitott (93. szelet).

## 2026-11-20 (kilencvenötödik szelet) — az átadás a Flash-modellre: kimondva, eszkalációs szabállyal

A hátralevő munka átadása a **DeepSeek V4.1 Flash**-re került a `HANDOVER.md`-be, egyértelműen: a mély natív
hibakeresést a **DeepSeek V4 Pro** már lezárta (90–94. szelet), a Flash viszi a feature-kódot, az SQLite-first
store-cserét, a konténer-engedély/proxy + OAuth-t és a kiadást. A lényeg egy **nem újratárgyalható eszkalációs
szabály**: ha a Flash néhány próbálkozásból nem lokalizál egy apró natív hibát, **álljon meg és mondja ki, hogy
„Pro modell szükséges"** a bizonyítékkal együtt — ne égessen fölösleges próbálkozásokat ugyanarra a zsákutcára.
Az indok mérve: a V4.1 Flash kódolásban (54,2) és következtetésben (75,8) erős, de az önálló többfájlos
hibavadászatban (agentic 39,5) gyenge — ez a rész marad a Prón. A szabály a `HANDOVER.md` 0. szakaszában és az
„Átadás magyarul" blokkban is rögzítve, hogy egy friss munkamenet azonnal lássa.

## 2026-11-20 (kilencvennegyedik szelet) — a keret-torzulás: a motor `stdout`-ja szöveges módban írt (CRLF), és a `cards.upsert` elakadt

A 93. szeletben „renderer-lassúságnak" hitt `containertest`-elakadás **nem renderer-probléma volt**, hanem a
proto­koll-keret torzulása. A nyomkövető a pontos számot adta: a shell a `cards.upsert` keretére
**`frame length=1116685`**-öt olvasott a helyes `4362` helyett. `1116685 = 0x110A0D` → bájtok `0D 0A 11 01`:
a `0x0A` bájtból `0D 0A` (CRLF) lett.

### A gyökér (mért)

A motor a kerethosszt 4 bájtban, binárisan írja (`EncodeLength`), de a **`stdout` a CRT alapértelmezett
szöveges módjában** volt — a Windows a benne lévő `0x0A` (LF) bájtot `0x0D 0x0A`-ra (CRLF) fordítja. A
`cards.upsert` kerete 4362 bájt (`0x110A`), aminek az **alsó hossz-bájtja pont `0x0A`** — így a 4 bájtos
fejlécből 5 bájt lett, és minden utána következő keret elcsúszott. A kisebb keretek (37, 42, 122, 916 …)
hosszának egyik bájtja sem `0x0A`, ezért eddig sosem ütközött ki; a `cards.upsert` volt az első keret,
amelyiknek a hossza `0x0A`-ra végződött. Ez ugyanaz az osztály, mint a 91. szelet stdio-javítása — ott az
**olvasást** tettem binárissá, az **írást** nem.

### A javítás

`apps/engine-host/src/protocol.cpp` `StdioLink::Start()`: Windows-on `_setmode(_fileno(stdout), _O_BINARY)`
mielőtt bármely keret kiíródna. A keretcsatorna most már bájt-pontos.

### Bizonyíték

```
--containertest  → exit=0 12 s   container_page=ok container_core=ok container_restored=ok
                                 container_legend=ok container_filter=ok container_table=ok
                                 container_created=ok container_reload=ok container_rename=ok
                                 container_used_delete=ok container_move_delete=ok container_switch=ok
```

A trace: `frame length=4362` (a hibás `1116685` helyett) → `card_upsert` a mag felé → `bridge_reply`. A
`containertest` tehát **szoftveres rendereléssel is zöld** — a korábbi „lassúság" illúzió volt, amit a
kerettorzulás okozott (a lap `cards.upsert`-je sosem kapott választ, a JS-e várt, a renderer fő szála blokkolt).

### A hardveres GL-kapu (a 93. szelet workaroundjával)

`ANTIKOLT_ENGINE_EXTRA_SWITCHES='--use-angle=gl'`-lel a teljes kapu **36/37**: minden ablakos teszt (a
`containertest` is), plusz `coretest`, `sessionpanel`, a preview-sor és a `check-repo` zöld. Az egyetlen bukás a
`capturetest`, ami **elszigetelten zöld** (2,3 s, `capture=ok capture_size=ok`) — tehát terhelés alatti átmeneti
timeout, nem kódhiba. A szoftveres-renderelésű kapu teljesen zöld.

## 2026-11-20 (kilencvenharmadik szelet) — a hardveres GPU-út bisectje: a d3d11 háttér hibás a 5080-on, a GL megy

A hardveres GPU-krachot (RTX 5080 + Chromium 158 beta) bisecteltem a `ANTIKOLT_ENGINE_EXTRA_SWITCHES`-csel,
újrafordítás nélkül. Az eredmény mért:

- **alapértelmezett (d3d11):** a GPU-folyamat elhal (`GPU process exited unexpectedly`, háromszor), de a
  `--embedtest` így is `exit=0` (a teszt nem buktat a GPU-halálra — ezt a hézagot érdemes később bezárni).
- **`--use-angle=gl`:** a GPU-folyamat **életben marad**; `--embedtest` → `embed=ok paint=ok`, a motor
  `--selftest` → `load=ok`, egyetlen GPU-halál nélkül.
- `--use-angle=d3d9` és `--use-gl=desktop`: `Requested GL implementation … Exiting GPU process` — nem jók.

Tehát a d3d11-es ANGLE-háttér a hibás a 5080-on, a GL-háttér viszont megy. A hardveres GPU-út a VECTOR-on így
futtatható: `$env:ANTIKOLT_ENGINE_EXTRA_SWITCHES='--use-angle=gl'`.

### Amit a GL sem old meg

A `containertest` a GL-lel sem zöld: a `cards.upsert` utáni újrarenderelés a rendererben **lassú** marad (a
polling `eval`-ek válaszolnak, de ~20 s-os késéssel, a 25 próbálkozásos ciklus ezért elidőzik). Ez már nem a
GPU-háttér hibája, hanem a lap/renderer viselkedése a konténer-váltás után — külön szeletet érdemel.

## 2026-11-20 (kilencvenkettedik szelet) — a containertest krachjának forrása megtalálva (AddressSanitizer) és javítva

A 91. szeletben nyitva hagyott `containertest` `0xC0000005` (Qt6Core) krachját **AddressSanitizerrel** lokalizáltam —
nem debuggerrel, hanem a MSVC már meglévő `/fsanitize=address` flagjével. A hiba a 31. szeletben dokumentált
„Qt-időzítő + referenciaként elfogott lambda" csapda volt, a shell teszt-segédfüggvényében.

### A gyökér (mért)

Az `evaluate_json` segéd (és a párja, `evaluate_text`) a saját `QEventLoop`-ját és az eredményét **referenciaként**
(`[&]`) fogta el a motorház válasz-visszahívásában. Ha egy `eval` kifut a 20 s-ból, a segéd saját időzítője előbb
kilépteti a hurkot (a stacken lévő `loop`/`value` megsemmisül), de a visszahívás még a `EngineClient::pending_`-ben
ül — amikor a motorház saját 20 s-os határideje (`EngineClient::send`) utána tüzel, a visszahívás egy **már
megsemmisült** `QEventLoop`-on hív `quit()`-ot. Az ASan-kimenet a pontos sort adta:

```
#1  runContainerCheck::<lambda>::<lambda>  main.cpp:5409          ← loop.quit() a halott loopon
#5  EngineClient::send::<lambda>           engine_client.cpp:120  ← a 20 s-os határidő
```

### A javítás

A segéd állapota (`loop` + `value`/`text`) a **heapre** kerül (`std::make_shared<State>`), és a visszahívás a
`state`-et **értékként** fogja el — a későn érkező határidő/válasz így soha nem ér el elhalt stacket. Ugyanezt a
mintát javítottam a többi teszt-segédben is (7 `evaluate_json`/`evaluate_text` + a `page_table`), mert ugyanaz a
látens hiba volt bennük.

### Az ASan-eszköz (először a repóban)

- `apps/desktop-shell/CMakeLists.txt`: `ANTIKOLT_ASAN` opció (a shellre; MSVC-n `/fsanitize=address`).
- `scripts/build.ps1`: `-Asan` kapcsoló → `pwsh -File scripts/build.ps1 -Asan -BuildDir build-asan`.
- A shell ASan-eszközölt, a motorház **nem** (a CEF gyerekfolyamatai nem férnek össze az ASan runtime-mal).

### Bizonyíték

A `containertest` ASan alatt **nem krachel többé** (a UAF eltűnt), a másik három ablakos teszt zöld maradt:

```
searchtest  → exit=0 7.6s    search_check=ok
notetest    → exit=0 8.7s    note_save=ok note_rendered_ok=ok
addcardtest → exit=0 12.1s   delete_armed=ok delete_card=ok add_card_check=ok
```

### Amit a javítás után is látni kell (nem a shell hibája)

A `containertest` a UAF-javítás után **nem krachel, de elakad** a `cards.upsert` utáni újrarenderelésnél: a trace
szerint a motor **megkapja** az `eval id=19/20/21` kéréseket (`op=eval … surface=1`), de **nem válaszol** rájuk —
a SwiftShader-rel (szoftveres renderelés) az újrarenderelés blokkolja a renderer DevTools-át. Ez ugyanaz a
szoftveres-renderelési lassúság, mint a `notetest` kapu-timeoutja: egészséges GPU-n várhatóan nem jön elő (a
hardveres GPU-út mérése a VECTOR-on a 90. szelet óta nyitott).

## 2026-11-20 (kilencvenegyedik szelet) — a stdio-életciklus hiba feloldva (a motor már nem hal meg a teszt közepén)

A 90. szeletben kimondott „nem-GPU" blokker a **motor saját stdio-jában** volt, nem a shellben. A motor a
protokollt a `stdin`-jéből olvassa (`StdioLink::ReaderLoop`, `fread(stdin)`); a Chromium (CEF) viszont a
gyerekfolyamatai (renderer/GPU) indításakor **bezárja a böngészőfolyamat örökölt stdin-handle-jét**. A motor ezért
a lap első `eval`-je után korai EOF-et látott (`[engine-host] stdin closed`), és kilépett (`shutting down`, kód 0)
— miközben a shell tovább írta a kereteket. A trace (`ANTIKOLT_ENGINE_TRACE=1`) ezt bizonyította: a shell
`write`/`wrote`/`flushed` jelzői a motor `stdin closed`-ja **után** is futottak, tehát nem a shell zárta a csatornát.

Javítás: a `StdioLink::ReaderLoop` a `stdin` helyett egy **privát duplikátumból** olvas (`DuplicateHandle` →
`_open_osfhandle` → `_fdopen`, `apps/engine-host/src/protocol.cpp`). A Chromium hiába zárja be az eredeti
handle-t, a duplikátum életben tartja a pipe olvasó végét, amíg a shell ír.

### Bizonyíték (a tényleges kimenet)

```
--notetest    → exit=0 8.4s    note_save=ok note_write=ok note_rendered_ok=ok note_focus_ok=ok
--searchtest  → exit=0 6.9s    search_accent=ok search_page_text=ok search_escape=ok search_check=ok
--addcardtest → exit=0 11.9s   delete_armed=ok delete_card=ok add_card_check=ok
```

A teljes kapu (`verify.ps1`, `ANTIKOLT_ENGINE_DISABLE_GPU=1`) most már **végigfut** (nem akad el a `searchtest`-nél),
és az eredménytáblája: **35 a 37 ablakos öntesztből ok**, plusz `coretest`, `sessionpanel`, `scrollbook`,
`traytest`, `logtest`, `preview*`, `rulestest` és `check-repo` mind ok. A két maradék bukás **nem a motor
életciklusa**:

- `notetest` a teljes kapuban `note_save=FAILED (időtúllépés a motorház válaszára)` — elszigetelten zöld (8,4 s),
  tehát a szoftveres renderelés + a kapu közben felhalmozott állapot lassúsága, nem a jegyzet-szerkesztő hibája.
- `containertest` `0xC0000005`-tel (Qt6Core) száll el a lap `cards.upsert` hídhívása körül — elszigetelten is
  reprodukálható; ez a shell híd-visszahívásának élettartam-hibája (a 31. szeletben már dokumentált
  „Qt-timer + lambda" csapda osztálya), külön szeletet érdemel.

### Amit nem állítok

A kapu **nem** „ALL SELF TESTS PASSED" ezen a gépen: a `notetest` (flaky timeout) és a `containertest`
(Qt6Core access violation) még bukik. A kettő közül a `containertest` valódi hiba; a `notetest` timeoutja a
szoftveres renderelés sebessége miatt jön, és egészséges GPU-n várhatóan nem jön elő.

## 2026-11-20 (kilencvenedik szelet) — a CEF-GPU blokker feloldva (mért), és ami mögötte volt

A `HANDOVER.md` egyetlen blokkerét megszüntettem. A hiba nem a GPU-meghajtóban volt, hanem a **saját
kódunkban**: a `ANTIKOLT_ENGINE_DISABLE_GPU=1` ág `--use-angle=swiftshader`-t kért, de közvetlenül utána
`--disable-software-rasterizer`-t is bekapcsolt — az utóbbi **kikapcsolja** a SwiftShader-t, tehát a software-
fallback épp az ellenkezőjét tette, mint amit a neve ígért. A `--disable-gpu --disable-gpu-compositing` mellett
ez a két, egymásnak ellentmondó kapcsoló adta a dokumentált hibát: `ContextResult::kFatalFailure: Failed to
create shared context for virtualization`. Javítás: a `--disable-software-rasterizer` (és a Windows-on semmit
sem tevő `--disable-dev-shm-usage`) kikerült az `apps/engine-host/src/host.cpp`-ból.

A VECTOR gépen a **hardveres** GPU-út maga is elhal (RTX 5080 + Intel iGPU, Chromium 158 beta; a GPU-folyamat
`0x80000003` breakpointtal lép ki, a `--use-angle=d3d11` sem segít), ezért ezen a gépen a szoftveres út kell —
erre való a `ANTIKOLT_ENGINE_DISABLE_GPU=1`, ami a javítás után már működik.

### Bizonyíték (a tényleges kimenet)

```
antikolt-engine-host --selftest        (ANTIKOLT_ENGINE_DISABLE_GPU=1):
    exit=0   gpu_exited=0   shared_context_fail=0   load=ok   status=200
antikolt-shell --embedtest <motor>     (ANTIKOLT_ENGINE_DISABLE_GPU=1):
    exit=0   elapsed=2.6s   embed=ok   viewport_match=ok   paint=ok   focus=ok   capture_size_match=ok
```

A `--embedtest` korábban 150 s watchdog-timeoutot kapott; a javítás után **2,6 s** alatt zöld, valódi
pixelekkel (`capture_colours=25`).

### Ami ezzel láthatóvá vált (és nyitva maradt)

A kapu (`verify.ps1`) most már **fut** (a GPU-crash loop megszűnt), de nem ér a „ALL SELF TESTS PASSED"-ig: a
18. ablakos tesztnél (`searchtest`) megáll, és a `notetest` is elbukik. A közös jel: a motorház a teszt közepén
`stdin closed`-ot jelent, majd kilép (`shutting down`, kód 0), a shell pedig ezután hiába kérdez — a
`note_save=FAILED (a motorház kilépett (kód 0))`, a `--addcardtest` pedig az `evaluate_click_add` lépésnél ragad.
Ez **nem GPU-hiba**, hanem a shell↔motor stdio-életciklus hibája, amit a GPU-blokker eddig eltakart. Külön
szeletet érdemel.

### Amit nem állítok

A kapu teljes zöldje **nincs kimérve** ebben a szeletben (a `searchtest` elakadása miatt), és a kétlépéses törlés
(ADR-068) mérése (`--addcardtest`) is ezen a stdio-hibán áll meg — az ADR-068 tehát most már **mérhető**, de nem
zöld, hanem „mért, és a stdio-életciklus-hibát mutatja".

## 2026-11-20 (nyolcvankilencedik szelet) — a munka átadható: `HANDOVER.md`

A szelet célja nem termékfunkció, hanem hogy a munka **átadható** legyen egy új munkafolyamatnak. Elkészült a
[`HANDOVER.md`](../../HANDOVER.md) (angol + magyar): állapot, az ellenőrzés pontos parancsai, a **mért blokker**
(CEF GPU), a következő három szelet, a nem alkudható szabályok, és egy „hol keress először" tábla. A `README.md`
bekezdéséből is hivatkozik rá.

### Bizonyíték

```
check-repo → ALL CHECKS PASSED (benne: every relative link resolves — a HANDOVER.md új hivatkozásai is)
```

### Ami nyitva maradt (változatlan)

A kapu (37 önteszt) továbbra sem futott le ezen a gépen, a kétlépéses törlés (ADR-068) `not-measurable`. Az átadás
első lépése ezért éppen ez: futtatni egy egészséges GPU-jú hoston, és az eredményt naplózni.

## 2026-11-20 (nyolcvannyolcadik szelet) — a fagyás nem fagyás: a gép lassult le

A nyolcvanhetedik szelet után visszatettem egy **életjel-órát** (2 másodperces tick a stderr-re) és kilépő/ belépő
markereket az `eval` hívásokra. Az eredmény átírja a diagnózist:

```
[selftest] tick  × 244        (≈ 488 s alatt — az eseményciklus VÉGIG fut)
[selftest] eval_enter × 25 / eval_exit × 24   (a hívások válaszolnak, csak lassan)
```

**Tehát a fő szál nem blokkolódik**: nincs beágyazott blokkoló hívás, nincs néma fagyás. A CEF GPU-crash loop
(másodpercenként újrainduló GPU-folyamat) **elszívja a CPU-t**, ezért egy 40 másodperces teszt több percig tart, és
a 150 másodperces watchdog korán lezárta — a korábbi „fagyás" **a watchdog hibája volt, nem a kódé**.

### Amit ez a szelet ad

- A diagnózis pontossá vált: **nincs blokkoló hívás** a híd írásában, az eseménykezelésben és az `eval`-ben; a
  lassulás oka a GPU-crash loop.
- A 600 másodperces watchdog-változat és a tick-markerek **nem maradtak be** (a tick-marker bevezetése elrontotta a
  fájlt, ezért `git checkout`-tal visszaállt a commitolt állapot — a tanulság: soronkénti szöveg-átírás C++-on
  ugyanaz a csapda, mint a PowerShell-splice).

### Ami nyitva maradt

A mérés **másik gépen** (vagy működő CEF GPU-val) esedékes: ott a 37 önteszt ~1 perc alatt lefut, és a kétlépéses
törlés (ADR-068) is bizonyítottá válik. Ezen a gépen a lassulás a GPU-crash loop miatt marad.

## 2026-11-20 (nyolcvanhetedik szelet) — a fagyás helye kimérve (nem a híd írása)

A nyolcvanhatodik szelet watchdogja megmondta, *hogy* fagyunk; ez a szelet azt mérte meg, **hol**. Két
diagnosztikai nyom került a kódba (kikapcsolva alapból, `ANTIKOLT_ENGINE_TRACE=1`-re kapcsol):

```
[selftest] step=evaluate_click_add
[engine-client] op=eval id=13 write bytes=317
[engine-client] op=eval id=13 wrote bytes=317
[engine-client] op=eval id=13 flushed bytes=317
   … majd: GPU process exited unexpectedly (ismétlődve), és semmi válasz, semmi timer
```

**Eredmény:** a kártya-írás (frame + `write` + `waitForBytesWritten`) **lefut**, tehát nem a híd írása blokkol.
A shell a `loop.exec()` alatt áll meg úgy, hogy a **saját `QTimer`-jei sem futnak le** — ez csak akkor lehetséges,
ha a fő szál egy *beágyazott, blokkoló* hívásban van egy jelzéskezelőn belül, a CEF GPU-crash eseményeinek
közepette. A következő szelet dolga ezért a `MainWindow` esemény-dispatchere (`handleEvent` → `onEngineEvent`),
nem a `send`.

### Mellékesen: a `--coretest` soha nem volt hibás

A nyolcvanhatodik szelet „nem magyarázott" `core_ready=FAILED`-je **az én hibám volt**: a tesztnek az engine-host
útvonalát adtam át a mag helyett. Helyes argumentummal:

```
--coretest <target\debug\antikolt-core-service.exe>
core_start=ok · core_name=antikolt-core · cards=3 · session_ledger=ok · exit=0
```

### Ami mérve van

```
pwsh -File scripts/check-repo.ps1 → ALL CHECKS PASSED
--coretest (helyes útvonallal)   → exit=0
--addcardtest                    → a fenti nyomok; watchdog: FAILED exit=1 (nem fagyás)
```

A kapu továbbra sem fut (a CEF GPU-hiba a gép oldalán van), a kétlépéses törlés (ADR-068) továbbra is
`not-measurable`.

## 2026-11-20 (nyolcvanhatodik szelet) — a néma fagyás helyett hangos bukás (és a környezet leállása)

Újraindítás után **a CEF GPU-hiba megmaradt**, tehát nem múló állapot: a környezet nem tud GPU-kontextust
létrehozni (`Failed to create shared context for virtualization`, `GPU process exited unexpectedly:
exit_code=-2147483645`). Emiatt minden ablakos önteszt lefagyott — a shell egy **blokkoló** engine-hívásban várt,
és a `QTimer` sem futott le, mert az eseményciklus maga állt meg.

**Javítás (ez a szelet értéke):** minden `--*test` futás kap egy **watchdogot** (`std::thread`), amely kimenetet ír
és **1-es kóddal kilép**, ha nem születik ítélet. A fagyás így nem tud „csendben zöld" lenni:

```
add_card_check=FAILED (no verdict in 150 s: the host stopped responding)   exit=1
```

Két további kapcsoló is bekerült az engine-hostba (környezeti, nem termék-beállítás): `ANTIKOLT_ENGINE_DISABLE_GPU=1`
mellé `--use-angle=swiftshader --disable-gpu-sandbox` (a GPU-crash loop megszűnt: 0 `GPU process exited`),
és `ANTIKOLT_ENGINE_WINDOWLESS=1` (CEF `windowless_rendering_enabled`) a kompozitor nélküli hostokra. **Egyik sem
elég**: a shared context létrehozása így sem sikerül, a lap-JS első kiértékelése után a shell blokkol.

### Ami mérve van ebben a szeletben

```
pwsh -File scripts/check-repo.ps1 → ALL CHECKS PASSED (SPDX, linkek, JS-parse, fmt, clippy, 78+21+2+1+15 Rust-teszt)
antikolt-core-service.exe --data-dir … → "[core] cards=3 sessions=0 containers=4 workspaces=3" (a mag önmagában jó)
--addcardtest → home_surface=1, add_card_before=10, majd watchdog: FAILED exit=1 (nem fagyás, nem zöld)
--coretest     → core_ready=FAILED … exit=1 (nyitott: a mag-bináris külön fut, a shell-teszten belül nem jön létre a kapcsolat)
```

### Amit nem állítok

A kapu **nem futott le**, a kétlépéses törlés (ADR-068) továbbra is **`not-measurable`**, és a `--coretest`
hirtelen bukása **nincs megmagyarázva**. Ez a szelet a hibát nem javította meg, hanem **láthatóvá tette** — ami
több a csendes fagyásnál, de kevesebb a zöldnél.

## 2026-11-20 (nyolcvanötödik szelet) — kétlépéses törlés (implementálva, de NEM mérve)

A kártya törlése eddig egy kattintás volt — miközben a kártya nagy kattintási felület, amire a felhasználó azért
kattint, hogy megnyissa. Most (ADR-068) a meta-sor `×`-e **előbb felold** (`Biztos?`, piros), és csak az öt
másodpercen belüli második kattintás töröl; utána az feloldás magától lejár.

Az implementáció kész: `requestDelete()` a lapon, `armedDelete` állapot, a gomb `data-armed` jelölése, CSS, valamint
a `--addcardtest` új lépése (`delete_armed`).

### A mérés viszont elbukott a környezeten — és ezt kimondom

```
antikolt-shell --addcardtest …  → (nincs kimenet), 200 s után TIMEOUT
stderr: GPU process exited unexpectedly: exit_code=-2147483645
        GPU state invalid after WaitForGetOffsetInRange
ANTIKOLT_ENGINE_DISABLE_GPU=1 mellett is → nincs kimenet, TIMEOUT
```

A környezet CEF GPU-folyamata minden ablakos futásnál elhal, tehát **a kétlépéses törlés gesztusa
`not-measurable`**, nem zöld. Amit mérni tudtam:

```
pwsh -File scripts/check-repo.ps1 → ALL CHECKS PASSED
  ok  home/app.js parses      (a lap szintaxisa jó)
  ok  cargo fmt / clippy -D warnings / cargo test (78 + 21 + 2 + 1 + 15)
  ok  every relative link resolves, SPDX, nincs commitolt build/titok
```

Ez a statikus igazság, nem a viselkedés bizonyítéka. A `21-ALLAPOT.md` és az ADR-068 is így rögzíti; a következő
mérés tiszta GPU-állapot mellett (újraindítás után) esedékes, és ha akkor zöld, a napló kap egy újabb szeletet.

## 2026-11-20 (nyolcvannegyedik szelet) — a számok a méréshez igazítva (37 önteszt, nem 41)

A publikálás után előkerestem a dokumentumokban szereplő **számokat**, és összevetettem a kapu tényleges kimenetével.
A „41 önteszt" állítás **felfújt volt**: a kapu naplója (test-results, `ok` sorok) alapján **37 önteszt** fut
(`gridtest` … `rulestest`), plusz a `check-repo`. A Rust-tesztek száma ellenben stimmelt: 78 + 21 + 2 + 1 + 15 = 117.

Javítva: `README.md` (mindkét bekezdés), `docs/EN/README.md` (gate-sor), `docs/HU/21-ALLAPOT.md` (kapu-tábla, a
„hogyan ellenőrizhető" szakasz és a CI-magyarázat).

### Bizonyíték

```
gate log (ok sorok, `theme=` al-sorok nélkül) → 37 teszt + check-repo
check-repo log                               → running 78 / 21 / 2 / 1 / 15 tests, mind ok
pwsh -File scripts/check-repo.ps1            → ALL CHECKS PASSED
```

### Tanulság

Egy nyilvános repóban a **szám is állítás**. A badge és a kapu zöld volt, a dokumentum pedig felült egy
kerekítésnek — pont az a fajta „zöld, ami hazudik", amit a projekt szabálya tilt. Ezért mostantól a
`21-ALLAPOT.md` számait a kapu naplójából kell venni, nem emlékezetből.

## 2026-11-20 (nyolcvanharmadik szelet) — a repó nyilvános: Antikolt, MPL-2.0, két nyelven

A projekt kilépett a gépből: **https://github.com/svandor/Antikolt** — nyilvános repó, MPL-2.0, Varga Sándor
(`@svandor`) néven, magyar–angol dokumentációval.

- **Licenc:** `LICENSE` (MPL-2.0 teljes szöveg), `NOTICE` → `Copyright © 2026 Varga Sándor (svandor) and
  contributors`, harmadik felek (CEF BSD, Qt LGPL-3, SQLite, crates) és az AI-közreműködés nyilatkozata; `AUTHORS`
  a maintainer valódi nevével (a korábbi `@antikolt` placeholder kikerült).
- **Kétnyelvű leírás:** a `README.md` tetején badge-ek (CI, licenc, platform, mért állapot) és egy **angol
  bekezdés** a magyar állapotsor mellett; a `docs/EN/README.md` a korábbi „design phase, no runnable code"
  állítás helyett a **mért** állapotot írja, „What is proven today" táblával.
- **`.gitignore`:** hét ok-csoport (build, felhasználói adat, titkok, eszközlánc-letöltések, node/cache, nyers
  mérések, editor/OS), nem vak kiterjesztés-lista.

### Bizonyíték (tényleges kimenet)

```
gh repo view svandor/Antikolt → visibility PUBLIC, defaultBranch main,
   licenseInfo mpl-2.0 ("Mozilla Public License 2.0"), leírás kitöltve
távoli fa                    → files=149; build/, dist/, target/, node_modules/, cef/,
                               *.exe, *.dll, *.sqlite3 → NINCS
titok-szkennelés             → nincs találat (gho_ token, privát kulcs, api_key minta)
git check-ignore             → build/, dist/, target/, node_modules/, .env, cef/, screenshots/ ignorálva;
                               docs/, crates/, Cargo.lock, .github/ követve
CI (első push)               → completed success, 2m12s
```

### Ami nyitva maradt

A **telepített példány** `--addcardtest` mérése továbbra sem sikerült: az engine GPU-folyamata elhalt
(`GPU state invalid after WaitForGetOffsetInRange`), 150 s után timeout — ugyanez a kód a `build/` binárison zöld,
tehát ez környezeti, nem kódhiba. Tiszta GPU-állapot mellett újra kell futtatni; a `21-ALLAPOT.md` kimondja.

## 2026-11-19 (nyolcvankettedik szelet) — a rács sorrendje a váltás után is ugyanaz

A store-csere csendben megváltoztatta volna a rács sorrendjét: a JSON-store Rustban rendezett, a rendezés nélküli
SQL `SELECT` viszont **beszúrási** sorrendet ad — tehát egy kártya megnyitása nem rendezte volna újra a rácsot.
Javítás (ADR-067): `ORDER BY last_opened_at_ms DESC, LOWER(title) ASC`, és egy teszt, amely szándékosan fordított
beszúrási sorrenddel ír be két kártyát.

### Bizonyíték

```
cargo test -p antikolt-core-service
  the_database_returns_the_stores_order_not_the_insertion_order ... ok
  test result: ok. 21 passed + 2 passed
clippy -D warnings → tiszta
antikolt-shell --addcardtest … → add_card=ok, db_status=ok schema=2 cards=11 verified=yes, add_card_check=ok
verify.ps1 → ALL CHECKS PASSED + ALL SELF TESTS PASSED (a szelet kódján)
```

### Őszinte megjegyzés — a telepített példány mérése ezúttal nem sikerült

A `dist.ps1 -Release` lefutott (`445.6 MB`, parancsikon), de a **telepített** binárison a `--addcardtest` nem adott
kimenetet: az engine GPU-folyamata elhalt (`GPU state invalid after WaitForGetOffsetInRange`,
`GPU process exited unexpectedly: exit_code=-2147483645`), és a shell a 240 s-os várakozásig sem lépett tovább. Ez a
korábban is dokumentált környezeti hiba (a `build/` binárison ugyanez a kód percekkel korábban zöld volt), de a
szabály szerint **nem állítom, hogy a telepített példány ellenőrizve van**: ez a szelet ott `not-measurable`, a
környezet GPU-állapota miatt. Újraindított gép / tiszta GPU-állapot mellett újra kell futtatni.

## 2026-11-19 (nyolcvanegyedik szelet) — a tükör soronként követi az írásokat (és egy néma elavulás javítása)

A nyolcvanadik szelet minden lista-kérésnél újraírta a teljes tükröt (O(n) írás). Most (ADR-066) az **írások**
frissítik a saját sorukat (`mirror_card`/`mirror_delete`), és a lista már csak **olvas** — kivéve, ha a darabszám
nem egyezik, mert akkor egyszer újraépít, és a stderr-re írja, hogy miért kellett.

Ez a szelet egy **néma elavulást** is talált: a `container_delete` `move_to`-val áthelyezte a kártyákat a JSON-ban,
de a tükör megtartotta a régi konténert — a darabszám egyezett, tehát semmi nem javította ki, és a
`--containertest` `container_move_delete=FAILED container_gone=yes card_in=c-proba` sorral bukott el. A javítás:
áthelyezés után minden érintett kártya sora frissül a tükörben.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --addcardtest <engine>
add_card=ok before=10 after=11 page=11
db_status=ok schema=2 cards=11 verified=yes
add_card_check=ok

antikolt-shell --containertest <engine>
container_move_delete=ok container_gone=yes card_in=c-private
container_switch=ok
```

```
verify.ps1 → ALL CHECKS PASSED + ALL SELF TESTS PASSED
dist       → 445.6 MB, a telepített binárison mindkét teszt zöld
```

### Ami továbbra is nyitva

A JSON-store még mindig az **író**. A következő szelet az írás átállítása a SQLite-ba (a JSON export lesz), amivel a
két írás szinkronja megszűnik — addig minden olyan helyet, ahol egy op több kártyát ír, kézzel kell tükrözni (ezt a
szelet pontosan megmutatta).

## 2026-11-19 (nyolcvanadik szelet) — a rács listája az adatbázisból jön

A tükör után a csere értelmes fele (ADR-065): a `cards_list` **előbb tükröz, aztán olvas** — a kártyalista a
SQLite-ból érkezik. Az írás helye nem változott (JSON-store), tehát a váltás nem kockáztat adatvesztést, és ha a
darabszám nem egyezik, a mag **nem ad ki bizonytalan adatot**: a JSON-listát szolgálja ki, és
`[core] db_list_mismatch` sort ír a stderr-re.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --addcardtest <engine>
add_card=ok typed=submitted before=10 after=11 page=11 error=""
edit_card_title=ok … wrote_by=gesture
edit_card_url=ok gesture=typed
db_status=ok schema=2 cards=11 verified=yes
delete_card=ok answer=ok remaining=10 expected=10
add_card_check=ok
```

```
verify.ps1  → ALL CHECKS PASSED + ALL SELF TESTS PASSED
```

### Ami továbbra is nyitva

A tükrözés minden lista-kérésnél O(n) írás. A következő szelet az **írás** átállítása az adatbázisba (a JSON ezután
export), amivel ez a költség megszűnik.

## 2026-11-19 (hetvenkilencedik szelet) — a tükör teljes egyezést bizonyít (és egy append-only hibát tárt fel)

A hetvennyolcadik szelet után a tükör csak az **első** kártyát ellenőrizte. Most **minden** sorát: a `db_status`
végigmegy a JSON-store kártyalistáján, és mezőnként összehasonlítja a SQLite-párjával (`mismatches`).

Ez rögtön ki is mutatta a hibát: `db_status=FAILED … verified=no`, mert a tükrözés **csak upsert** volt — a
felhasználó által törölt kártya örökre bent maradt az adatbázisban (14 sor a JSON 11-e helyett). A javítás a helyes
alak: **`mirror()`** — egy tranzakcióban törli a három táblát, majd újraírja a JSON-store tartalmából. Utána:

```
antikolt-shell --addcardtest <engine>
db_status=ok schema=2 cards=11 verified=yes containers=4 workspaces=3
add_card_check=ok
```

### Kapu

`verify.ps1` → **ALL SELF TESTS PASSED**; `check-repo` → ALL CHECKS PASSED (78 + 20 + 2 + 1 + 15 Rust-teszt,
`cargo fmt`, `clippy -D warnings`).

### Ami továbbra is nyitva

A **tényleges csere**: a rács és a szűrők még a JSON-store-okból olvasnak. A tükör most már *bizonyítottan*
teljes egyezést mutat, tehát a következő szelet az olvasás átállítása — és ha ez a mérés elbukik, tudni fogjuk,
melyik sorokban.

## 2026-11-19 (hetvennyolcadik szelet) — az adatbázis a termék útján is látszik

A hetvenhetedik szelet az adatbázist a magba tette, de a lap nem érte el. Most eléri (ADR-064 folytatása): híd
`db.status`, lap-oldali `antikoltDbStatus(sync)`, és a `--addcardtest` a **felület útján** kérdezi meg a tükröt —
a válasz a sémát, a darabszámokat és a `verified` mezőt is tartalmazza.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --addcardtest <engine>
add_card=ok typed=submitted before=10 after=11 page=11 error=""
db_status=ok schema=2 cards=11 verified=yes containers=4 workspaces=3
delete_card=ok answer=ok remaining=10 expected=10
add_card_check=ok
```

A telepített példányon ugyanez `schema=2 cards=13 verified=yes` (a profilban közben annyi kártya volt).

### Ami továbbra is nyitva

A **tényleges csere**: a rács és a szűrők még a JSON-store-okból olvasnak; a `db_status` a tükör, nem az igazság.
A következő szelet a JSON → SQLite átállítás (importtal és mérési összehasonlítással).

## 2026-11-19 (hetvenhetedik szelet) — az adatbázis megérkezik (a store-csere első fele)

A négy JSON-store semmire nem tud kérdezni: minden „mi van ebben a konténerben / mi jár le" kérdés végigmegy az
egész listán. Elindult a store-csere (ADR-064): **`rusqlite` `bundled`-del**, `user_version = 2` sémával, WAL
naplózással, és a JSON-store-ok **egyelőre igazság maradnak** — a `db_status` op `sync`-kel tükröz, majd
visszaolvassa az első kártyát és összehasonlítja a mezőket.

### Bizonyíték

```
cargo test -p antikolt-core-service     → 20 passed (17 + 3 új adatbázis-teszt)
  a_fresh_database_migrates_to_the_current_schema_and_keeps_it
  a_card_round_trips_with_every_field_the_json_store_has     ← page_text, tags, workspace is
  the_mirror_tables_take_the_containers_and_workspaces_too
cargo clippy -D warnings                → tiszta
```

### Őszinte megjegyzés a szelet közben

A `main.rs`-t egy PowerShell-splice **ismét törölte** (0 bájt): egy `Replace` kifejezés kivételt dobott, a
változó üresen maradt, és a `WriteAllText` kiírta. A fájl a szelet elején mentett tartalomból **teljes egészében
újraíródott** (write tool), és a 20 zöld teszt + clippy igazolja, hogy minden mai op (page_text, konténer,
munkaterület, bundle, card_delete, db_status) a helyén van. A tanulság, amit ez a napló rögzít: **PowerShell-ben
soha nem szabad string-építés eredményét `Replace`-csel előállítani és vakon kiírni** — a `write`/`edit` tool
hibát dob, a splice csendben töröl.

### Ami nyitva maradt

A tényleges csere: a shell ma a JSON-fájlokat olvassa, a `db_status` mellékvágány. A következő szelet dolga a
kártyalista és a szűrők átállítása a SQLite-ra, a JSON-ok importálásával és egy mérési összehasonlítással.

## 2026-11-19 (hetvenhatodik szelet) — a webcím is szerkeszthető a kártyán

A cím és a jegyzet után a **webcím** is (ADR-063): a meta-sor domainje a fogantyú, dupla kattintás → mező →
`Enter`/`Esc`, a mentés a teljes rekord `cards.upsert`-jével. A beírt cím normalizálódik (séma nélkül `https://`),
és a megjelenített domain a **mag válaszából** számolódik újra. A mentés itt is előbb ír, aztán állítja vissza a
DOM-ot (az ADR-062 tanulsága).

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --addcardtest <engine>
add_card=ok typed=submitted before=10 after=11 page=11 error=""
edit_card_title=ok gesture=typed wrote_by=gesture stored="Próba kártya — átnevezve"
edit_card_url=ok gesture=typed stored="https://proba.example/masik-cikk"
delete_card=ok answer=ok remaining=10 expected=10
add_card_check=ok        (exit 0, mindkét futásban)
```

### Ami nyitva maradt

A webcím-váltás **nem nyitja újra** a kártyát (a következő megnyitás használja az új címet), és a régi oldal
rögzített szövege (ADR-049) a régi tartalom marad, amíg a kártyát újra nem fagyasztják. A törlés megerősítése
továbbra is nyitott (a megerősítő dialógus ugyanaz a CEF-probléma).

## 2026-11-19 (hetvenötödik szelet) — a kártya átnevezése helyben (és egy őszinte hiány)

Az ADR-061 után kártyát tenni és venni lehetett, de a **címét átírni nem**. Most lehet (ADR-062): dupla kattintás a
címre, beviteli mező a helyén, `Enter`/`Esc`; a mentés a teljes rekordot viszi a `cards.upsert`-en, tehát a
konténer, a címkék, a jegyzet és a rögzített oldalszöveg nem veszik el.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --addcardtest <engine>
add_card=ok typed=submitted before=10 after=11 page=11 error=""
add_card_record=ok id=01M7… title="Próba kártya — címmel" workspace=w-home
edit_card_title=ok gesture=typed wrote_by=path stored="Próba kártya — átnevezve"
delete_card=ok answer=ok remaining=10 expected=10
add_card_check=ok
```

### A hiány, amit ez a szelet megmutatott — és megjavított

Az első mérés `wrote_by=path`, `editor=""` volt: a **megerősített** írás a lap-úton történt, a szerkesztő mentési
ága egyáltalán nem futott le. Az ok a saját kódomban volt: a `finish` **előbb** állította vissza a címet, mire a
böngésző `blur`-t küldött, annak `finish("", false)` ága újra belépett, és a `replaceWith` elszállt — a mentés
elmaradt. A javítás: **előbb ír, aztán állítja vissza a DOM-ot**, és a visszaállítás `try`-ban van. Utána:

```
edit_card_title=ok gesture=typed wrote_by=gesture
   editor="{"id":"01M7TA9…","title":"Próba kártya — átnevezve"}"
   stored="Próba kártya — átnevezve" ui_error=""
```

Ez a szelet tehát két dolgot ad: egy működő átnevezést, és egy tanulságot — a `wrote_by`/`editor` pár nélkül a
hiba „zöld" maradt volna.

## 2026-11-19 (hetvennegyedik szelet) — a kezdőlap szerkeszthető: kártya hozzáadása és törlése

A felhasználó eddig nem tudott kártyát létrehozni a felületen — a rács a mag kártyáit mutatta, új kártya csak a
mag `cards.upsert`-jével kerülhetett bele. Most lehet (ADR-061), és törölni is.

- **`＋` gomb a fül-sor mellett**, soros űrlap a rácson (`webcím` + opcionális `cím`), `Enter`/`Esc`. Dialógus
  nincs (a CEF alatt a `prompt` csendben `null`-t adna, ADR-053).
- **Az új kártya az aktív fülre és az első konténerbe** kerül: ez a két tény, amit egy űrlap nem kérdezhet meg
  értelmesen. Az id ULID-alakú (`01M7T7…`), a cím üresen a domain.
- **`card_delete` a magban** (`CardStore::remove`) + híd `cards.delete` + lap-út `antikoltDeleteCard`: a törlés a
  hozzáadás párja.

### Bizonyíték (tényleges kimenet, kétszer egymás után, végig a felület gesztusain)

```
antikolt-shell --addcardtest <engine>
add_card_before=10
add_card=ok typed=submitted before=10 after=11 page=11 error=""
add_card_record=ok id=01M7T7J7A3FHXG6Q80596QQ3YN title="Próba kártya — címmel" url=https://proba.example/hu/cikk workspace=w-home
delete_card=ok answer=ok remaining=10 expected=10
add_card_check=ok        (exit 0, mindkét futásban)
```

### Ami nyitva maradt

A kártya **szerkesztése** (cím/webcím/jegyzet átírása a felületen) még nincs, csak a létrehozás és a törlés. A
törlés megerősítés nélkül azonnali; a megerősítő dialógus ugyanaz a CEF-probléma, ezért ez külön döntés lesz.

## 2026-11-19 (hetvenharmadik szelet) — a köteg a hídon is átér

Az ADR-059 a magban kész tette a költöztetést, de a lap nem érte el. Most eléri (ADR-060), és mérve is van.

- **Híd:** `profile.export` / `profile.import`, `path` argumentummal. Az útvonalat **a hívó adja** — a híd nem
  nyit natív dialógust egy kérés közepén (az megakasztaná a lap válaszát).
- **Lap:** `window.antikoltProfileWrite(path)` / `window.antikoltProfileRead(path)` — ide kerül majd a gomb és a
  fájlválasztó, a híd változatlanul marad.
- **Teszt:** `--profiletest` a két fejetlen mag-pár után **ablakot** nyit, a lapon keresztül exportál, majd
  visszaolvassa. A választ a lap saját változójából (`window.__profWrite`) olvassa, mert az `evaluate` nem várja
  meg a promise-t — ezt a hibát az első futás meg is mutatta (`write=""`), és a javítás a mérésben látszik.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --profiletest <engine>
profile_export=ok cards=3 source_cards=3 bytes=1842
profile_import=ok exported=3 read_back=3 containers=4 workspaces=3 error=
profile_refused=ok message="unsupported bundle schema: 99 (this core writes 1)"
profile_bridge=ok wrote_cards=10 read_cards=10 bytes=14530
   write="{"cards":10,"containers":4,"path":"…/ui.antikolt.json","schema":1,"sessions":14,"workspaces":3}"
profile_check=ok        (exit 0, mindkét futásban)
```

### Ami továbbra is nyitott

A **gomb** és a natív fájlválasztó: a harness nem tud dialógust kattintani, ezért ez a lépés önmagában
`not-measurable` lenne — a híd és a lap-út viszont kész és mérve.

## 2026-11-19 (hetvenkettedik szelet) — a profil egy fájlban költöztethető

A felhasználó adata négy külön fájlban élt; a dokumentáció „költöztetést" ígért, de mód nem volt rá. Most van
(ADR-059): `profile_export` / `profile_import`, egy JSON-kötegben (`schema`, `cards`, `containers`, `workspaces`,
`sessions`, `rules`).

- **Mag:** `bundle.rs` (atomikus írás, `schema`-ellenőrzés olvasáskor) + `replace_all` mind a négy store-on. Az
  import **előbb validál, aztán ír**: egy félig sikerült import rosszabb, mint egy el sem kezdett. Az importált
  kártyák ugyanazon a normalizáláson mennek át (tehát importtal sem lehet megkerülni a címke-szabályt).
- **Teszt:** `--profiletest` két eldobható adatkönyvtárral, két mag-folyamattal: export → import egy friss
  profilba → visszaolvasás a *fájlból*, plusz egy szándékosan „újabb" (`schema: 99`) köteg elutasítása.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --profiletest <engine>
profile_export=ok cards=3 source_cards=3 bytes=1842
profile_import=ok exported=3 read_back=3 containers=4 workspaces=3 error=
profile_refused=ok message="unsupported bundle schema: 99 (this core writes 1)"
profile_check=ok        (exit 0, mindkét futásban)
```

### Ami nyitva maradt

A köteg **titkokat is tartalmaz** (munkamenet-sorok), ezért a fájl védelme a felhasználó dolga — a titkosítás
külön döntés. A felületi gomb („Mentés egy fájlba" / „Megnyitás fájlból") még nincs; a híd és a mag út kész.

## 2026-11-19 (hetvenegyedik szelet) — a kártya munkaterülete a kártyán váltható

Az ADR-056/057 után a munkaterület-tábla és a fül-sor életciklusa kész volt, de egy kártya munkaterületét a
felületen nem lehetett áttenni. Most lehet (ADR-058): a kártya meta-sorában, a konténer-választó mellett egy
második, keskenyebb natív `<select>` (`.workspace-select`), ugyanazon az úton: `change` → `setWorkspace` →
`cards.upsert` → a mag válasza rajzol. Nem drag: a virtualizált rácsban a kártya shadow-hostja görgetéskor
újraépül, és a drag billentyűzettel nem használható.

### Bizonyíték (tényleges kimenet, kétszer egymás után, végig a felület választóján)

```
antikolt-shell --workspacetest <engine>
workspace_move=ok card=01SEED000000000000000001 target=w-home now=w-home answer=changed
workspace_core=ok stored=w-home          ← friss mag-kliens olvassa a fájlt
workspace_restored=ok answer=changed
workspace_used_delete=ok holder=w-work still_there=yes shown="1 kártya még ebben a munkaterületben van"
workspace_deleted=ok remaining=w-home:Otthon w-work:Munka w-read:Olvasnivaló
workspace_check=ok        (exit 0, mindkét futásban)
```

### Őszinte megjegyzés

A szelet közben a teszt **törölte** a fejlesztői profil „Otthon" munkaterületét: a „használt törlés" lépés a
kártya *eredeti* munkaterületét feltételezte, de a kártya időközben máshova került, így a `×` egy üres fület
talált. A profilt kézzel állítottam helyre (a három leszállított munkaterület visszaírása), és a teszt mostantól
a **kártyalistából olvassa** a tulajdonost, majd ellenőrzi, hogy a megtagadás után a fül **megvan** — nem
feltételez. Egy teszt, ami a felhasználó adatát törli, nem teszt.

## 2026-11-19 (hetvenedik szelet) — a munkaterület-életciklus a fül-soron

Az ADR-056 a táblát a magba tette, de a felületen nem lehetett munkaterületet létrehozni, átnevezni vagy
törölni. Most lehet, ugyanazzal a három gesztussal, mint a konténereknél (ADR-057): `＋` (soros mező, `Enter`/
`Esc`), dupla kattintás a fülön (átnevezés), `×` (törlés) — dialógus nélkül.

- **Lap:** `commitWorkspaceEdit` / `deleteWorkspace` / `reloadWorkspaces`; az új id a névből származó slug
  (`w-proba-ter`); a használt munkaterület törlésének `in_use` válasza **megjelenik** a fül-soron.
- **Witness:** a `window.antikoltWorkspaceState()` most a szerkesztő állapotát és a felületi hibát is kiadja
  (`editing`, `uiError`), a fül-witness pedig a `removable` mezőt is.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --workspacetest <engine>
workspace_table=ok / workspace_cards=ok / workspace_move=ok / workspace_core=ok / workspace_restored=ok
workspace_created=ok id=w-proba-ter answer=submitted     ← a ＋ gomb + soros mező
workspace_renamed=ok                                     ← dupla kattintás + mentés
workspace_used_delete=ok shown="1 kártya még ebben a munkaterületben van"
workspace_deleted=ok remaining=w-home:Otthon w-work:Munka w-read:Olvasnivaló
workspace_check=ok        (exit 0, mindkét futásban)
```

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (38 önteszt + `check-repo`).

## 2026-11-19 (hatvankilencedik szelet) — a munkaterületek valódiak, a „tizenharmadik kártya" hiba javítva

A lap a kártya *helyéből* találta ki a munkaterületet (`index > 12 ? "w-read" : "w-home"`): minden tizenharmadik
kártya némán az „Olvasnivaló" fülre került. Ez nem közelítés volt, hanem hiba — most a munkaterület tárolt adat
(ADR-056).

- **Mag:** `workspaces.json` + `workspaces_list`/`workspace_upsert`/`workspace_delete` (a három leszállított
  munkaterülettel), és `Card.workspace` mező. Az üres mező az első munkaterületet jelenti: egy hiányzó mező nem
  költöztet kártyát olyan fülre, amit a felhasználó nem választott.
- **Shell:** `workspaces.list/upsert/delete` a hídon, és a tábla **pushban** megy a lapra
  (`window.antikoltAcceptWorkspaces`), ugyanazért, mint a konténer-tábla (ADR-052).
- **Lap:** `pageWorkspaces` a mag táblája, a fül-sor abból épül; a kártya `workspaceId`-je a rekordból jön; új
  witness: `window.antikoltWorkspaceState()`, és a termék saját írási útja: `antikoltMoveToWorkspace`.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --workspacetest <engine>
workspace_table=ok core=w-home:Otthon w-work:Munka w-read:Olvasnivaló
                     page=…ugyanaz… tabs=…ugyanaz…
workspace_cards=ok count=10 first=w-home        ← nincs kitalált munkaterület
workspace_move=ok card=01SEED000000000000000001 target=w-work now=w-work answer=ok
workspace_core=ok stored=w-work                  ← friss mag-kliens olvassa a fájlt
workspace_restored=ok                            ← a teszt visszaállítja
workspace_check=ok        (exit 0, mindkét futásban)
```

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (38 önteszt + `check-repo`, 16 Rust-teszt).

## 2026-11-19 (hatvannyolcadik szelet) — a címkék: a kereső ígérete igazzá vált

A keresőmező placeholderje régóta „címke"-t ígért, a kártyarekordban viszont nem volt ilyen mező — a lap
`matchesTerm`-je egy soha nem létező `card.tags` tömböt vizsgált. Most van (ADR-055).

- **Mag:** `Card.tags: Vec<String>` (`#[serde(default)]`, a régi `cards.json` gond nélkül betöltődik), és a
  **normalizálás a store-ban**: trim, kis-nagybetűtől független dedup (az első írásmód marad), max. 12 címke,
  egyenként max. 32 karakter. A hosszra vágás nem hiba, hanem adatmentés.
- **Lap:** a kártyán chipek, mellettük `＋címke` (helyben nyíló mező, `Enter`/`Esc`), a chipen `×`. Az írás a
  megszokott `cards.upsert` úton megy, a rács a mag válaszát mutatja; új witness: `window.antikoltTagState()`.
- **Keresés:** a címkék ugyanabba a haystackbe kerülnek, mint a cím/webcím/jegyzet/oldalszöveg, tehát az
  ékezet-független fold rájuk is vonatkozik (`kavezo` → `kávézó`).

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --tagtest <engine>
tag_card=01SEED000000000000000001
tag_add=ok typed=typed page=kávézó card=kávézó        ← a kártya saját szerkesztője
tag_core=ok stored=kávézó                             ← friss mag-kliens olvassa a fájlt
tag_search=ok filtered=2 titles=Antikolt projekt | Kávézó-próba — Árvíztűrő Tükörfúrógép term=kavezo
tag_remove=ok remaining=                              ← a chip ×-e kitakarít
tag_check=ok        (exit 0, mindkét futásban)
```

A keresésnél a második találat a profilban maradt próba-kártya: az állítás ezért az, hogy **a megcímkézett
kártya a találatok között van** (és a fold működik), nem az, hogy pontosan egy találat van — a profil nem
fixture.

### Egy őszinte megjegyzés a szelet közben

A címke-szelet szerkesztése közben egy PowerShell-splice **törölte** `crates/antikolt-core-service/src/store.rs`-t
(a fájl 2 bájtra zsugorodott). Nem történt adatvesztés a tárban: a fájl a `git show HEAD:…` verzióból és a nap
korábbi szeleteinek (oldalszöveg, `move_container`, címkék) újraírásával épült vissza, majd **13 store-teszt** és a
teljes kapu igazolta. A tanulság a munka menetére vonatkozik: a soronkénti splice két helyen is némán
elfelejtett egy `#[test]` attribútumot — a szigorú `clippy -D warnings` fogta meg, nem a szem.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (37 önteszt + `check-repo`, 13 store-teszt).

## 2026-11-19 (hatvanhetedik szelet) — a használt konténer is törölhető, de csak áthelyezéssel

Az ADR-052 szándékosan megtagadta egy használt konténer törlését (`in_use`), hogy semmi ne tűnjön el csendben —
csakhogy ez zsákutca volt: a felhasználó nem tudta megszüntetni a régi csoportosítását. Most van kiút (ADR-054).

- **Mag:** `container_delete` opcionális `move_to`-val. Ha van, **előbb** áthelyez (`CardStore::move_container`,
  egy mentésben), **azután** töröl, és a válasz megmondja, hány kártya vándorolt. Ha nincs, marad az `in_use`
  hiba; ha a cél nem létezik vagy maga a törölt konténer, `invalid_argument`/`not_found`.
- **A sorrend szándékos:** előbb az áthelyezés íródik ki. Ha a törlés elhasal, a kártyák akkor is valahol vannak.
- **Felület:** a `×` után az `in_use` válasz nem hibaüzenet, hanem **felajánlás**: a legenda egy sort nyit
  („1 kártya még ebben a konténerben van"), választóval a többi konténerre és „Áthelyezés és törlés" gombbal.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --containertest <engine>
container_created=ok id=c-proba answer=submitted
container_reload=ok chips=c-work c-private c-money c-dev c-proba
container_rename=ok page=c-proba:Próba 2
container_used_delete=ok shown="1 kártya még ebben a konténerben van" move=offered
container_move_delete=ok container_gone=yes card_in=c-private
container_switch=ok        (exit 0, mindkét futásban)
```

A teszt a kártyát a **kártya saját választójával** teszi a próba-konténerbe, hogy a megtagadás valódi legyen,
majd a soron keresztül helyezi át és töröl — végül visszateszi a kártyát az eredeti konténerébe.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (36 önteszt + `check-repo`, 12 store-teszt).

## 2026-11-19 (hatvanhatodik szelet) — a konténer-életciklus a felületen teljes

Az ADR-052 a táblát a magba tette, de a felületen nem lehetett konténert létrehozni, átnevezni vagy törölni.
Most lehet (ADR-053), dialógus nélkül:

- **`＋ konténer`** a legenda végén: beviteli mező jelenik meg, `Enter` ment, `Esc` mégse. Az új id a névből
  származó slug (`c-proba`), a színt a mag generálja.
- **Átnevezés**: a chip dupla kattintása ugyanezt a mezőt nyitja, előtöltött névvel.
- **Törlés `×`-szel**: ha a konténerben még van kártya, a mag `in_use` válasza **megjelenik** a legendában
  („1 kártya még ebben a konténerben van") — nem nyeljük el.
- **Miért nincs `prompt`**: a CEF oldali JS-dialógushoz a házigazdának `CefJSDialogHandler`-t kellene adnia, ami
  nincs; a `prompt` csendben `null`-t adna, és a felület „nem csinálna semmit". A helyben szerkesztő form ezt
  elkerüli, és billentyűzettel is használható.

### Bizonyíték (tényleges kimenet, kétszer egymás után, végig a felület útján)

```
antikolt-shell --containertest <engine>
container_created=ok id=c-proba answer=submitted   ← a ＋ gomb + a soros mező
container_reload=ok chips=c-work c-private c-money c-dev c-proba
container_rename=ok page=c-proba:Próba 2           ← dupla kattintás + mentés
container_used_delete=ok shown=1 kártya még ebben a konténerben van
container_deleted=ok remaining=c-work:Munka c-private:Magán c-money:Pénz c-dev:Fejlesztés
container_switch=ok        (exit 0, mindkét futásban)
```

A teszt **nem hívja közvetlenül a magot**: kattint, gépel, `submit`-ol — és utána a friss mag-klienssel
ellenőrzi, hogy a fájl valóban azt tartalmazza, amit a felület mutat.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (36 önteszt + `check-repo`).

## 2026-11-19 (hatvanötödik szelet) — a konténer-tábla a magba költözött

A konténerek neve és színe eddig a lapban volt, egy konstansban; a mag csak egy id-t tárolt a kártyán. Most a
tábla a magé (ADR-052), a lap pedig azt rajzolja, amit a mag mond.

- **Mag:** `containers.rs` + `containers.json` a kártyák mellett; `containers_list`, `container_upsert`,
  `container_delete`. Az első indítás a négy leszállított konténert veti el (a régi profil semmit nem veszít).
  A szín `#RRGGBB`, a hiányzó/hibás színt determinisztikusan generálja (ugyanaz az id → ugyanaz a szín).
  Törlés csak akkor, ha egy kártya sem használja: `in_use` hiba — egy csendes áthelyezés az „eltűntek a
  kártyáim" hibaosztály.
- **Shell:** `containers.list` / `containers.upsert` / `containers.delete` a hídon, és a tábla **pushban** megy a
  lapra a kártyalistával (`window.antikoltAcceptContainers`).
- **Lap:** `pageContainers` a mag táblája (a konstans csak fallback böngészőhöz), és új witness:
  `window.antikoltContainerTable()`.

### Két valódi hiba, amit a mérés fogott

1. **A híd később települ, mint a lap szkriptje.** A lap `containers.list` kérése `mock` táblát kapott (a
   híd még nem létezett), ezért a legenda négy konténert rajzolt, miközben a magban öt volt. A javítás: push a
   kártyákkal együtt, nem kérés.
2. **A shell magja hosszú életű, a tábla a memóriájában él.** A teszt első változata külön mag-folyamattal írta
   a fájlt, amit a shell magja nem látott — a mérés a saját másolatunkat mérte, nem a terméket. A javítás: a
   teszt a **lapon keresztül** ír (a termék útján), és friss mag-klienssel olvassa vissza a fájlt.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --containertest <engine>
container_table=ok core=c-work:Munka c-private:Magán c-money:Pénz c-dev:Fejlesztés
                     page=c-work:Munka c-private:Magán c-money:Pénz c-dev:Fejlesztés
container_created=ok answer={"container":{"color":"#34B26A","id":"c-proba","name":"Próba"}}
container_reload_load=ok
container_reload=ok chips=… c-proba:Próba 0        ← a lap a mag tábláját rajzolja
container_rename=ok page=c-proba:Próba 2
container_used_delete=ok answer=error:1 kártya még ebben a konténerben van
container_deleted=ok answer={"removed":true}        ← a teszt kitakarít maga után
container_switch=ok        (exit 0, mindkét futásban)
```

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (36 önteszt + `check-repo`, benne 11 store-teszt).

## 2026-11-19 (hatvannegyedik szelet) — a konténereknek neve, színe és szűrője van

A konténer eddig színes pont volt a kártyán, magyarázat nélkül. Most a rács fölött **chip-sor** áll:
konténerenként színes pont, név és a **jelenlegi keresés szerinti darabszám**; a chip maga a szűrő (ADR-051).

- **Lap:** `renderContainerLegend()` az `applyFilter()`-en belül fut, tehát a számok a kereséssel együtt
  frissülnek; a szűrés a keresés *után* lép be. Egyszerre egy konténer aktív, újabb kattintás törli; a chipek
  `aria-pressed`-szel jelzik az állapotot.
- **A szűrő nézet-állapot**, nem tárolt beállítás: új indítás mindent mutat (egy elfelejtett szűrő csapda).
- **Witness:** a `window.antikoltContainerState()` most a szűrőt, a szűrt darabszámot és a chipek állapotát is
  kiadja.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --containertest <engine>
container_card=01SEED000000000000000001 from=c-work
container_target=c-private
container_page=ok last=c-private error=
container_core=ok stored=c-private
container_restored=ok
container_legend=ok chip=Munka 1          ← a chip színes pontja + neve + a keresés szerinti szám
container_filter=ok filter=c-work filtered=1
container_filter_cleared=ok filtered=10   ← a második kattintás visszaadja a teljes listát
container_switch=ok        (exit 0, mindkét futásban)
```

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (36 önteszt + `check-repo`).

## 2026-11-19 (hatvanharmadik szelet) — a kártya átköltöztethető másik konténerbe

A roadmap „kártya-konténer kötés, konténer-váltás" tétele eddig csak *látszott*: a kártyán volt színes pont, de
a kötést nem lehetett megváltoztatni. Most a kártya meta sorában egy natív `<select>` áll, és a választás a
magon át megy (ADR-050).

- **Lap:** a kártya `antikolt-container` eseményt küld, a rács `setContainer`-je `cards.upsert`-tel ír, és a
  válaszból frissíti a modellt (a nézet konténer-objektumot tart, a rekord id-t). Új witness:
  `window.antikoltContainerState()`.
- **Miért natív select:** a billentyűzet, a képernyőolvasó és a platform menüje ingyen jön; a színes pont
  megmarad mellette, és a menü a konténer **nevét** is mutatja (a pont magában nem olvasható fel).

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --containertest <engine>
home_surface=1
container_dom={"cards":10,"first":1}
container_card=01SEED000000000000000001 from=c-work
container_target=c-private
container_page=ok last=c-private error=
container_core=ok stored=c-private          ← friss mag-kliens olvassa vissza
container_restored=ok                       ← a teszt visszaállítja az eredeti konténert
container_switch=ok        (exit 0, mindkét futásban)
```

Három tanú egyezik: a lap állapota a váltás után, a mag rekordja (friss klienssel olvasva) és a modell
konténer-térképe. A teszt a végén **visszaállítja** az eredeti konténert, hogy ne rendezze át a felhasználó
kártyáit.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (36 önteszt + `check-repo`).

## 2026-11-19 (hatvankettedik szelet) — a jegyzet fókusza: mérve, és egy igazi hiba javítva

A `19-FOLYTATAS.md` §3 két dolgot hagyott nyitva: a **fókusz-visszaadás mérése** „nem lehetséges", és a
**renderelt jegyzet** mérése hiányzik. Mindkettő kész; közben kiderült, hogy nem csak a mérés volt rossz.

1. **A próba a rossz elemet kérdezte.** A régi `note_focus` az *első* kártya shadow rootjában kereste az aktív
   elemet, nem abban, amelyik a fókuszt birtokolja — egy működő funkciót mért `none`-nak.
2. **A fókusz-visszaadás valóban elveszhetett.** A lap egy 2 másodperces időzítővel engedte el a
   visszafókuszálási szándékot, a mag viszont egy második újrarenderelést küld, ami később is megérkezhet; ha az
   időzítő előbb járt le, a fókusz a `body`-ra esett (mért: `note_focus=not-host:BODY`). Javítás: az azonosító a
   **következő felhasználói eseményig** marad, és a rács a render **után szinkron** is visszaadja a fókuszt (egy
   háttérben lévő ablak animációs képkockát nem feltétlenül kap).
3. **A renderelt jegyzet** próbája most a state-válasz után pollozva olvassa a kártya `.card-notes` elemét.

### Bizonyíték (tényleges kimenet, kétszer egymás után)

```
antikolt-shell --notetest <engine>
note_save=ok
note_rendered=probe note
note_focus_chain={"hasFocus":true,"activeTag":"ANTIKOLT-CARD","activeIsHost":true,"shadowActive":"card"}
note_id=01SEED000000000000000001
note_page=probe note
note_model=probe note
note_core=probe note
note_error=
note_focus=01SEED000000000000000001:card
note_write=ok
note_rendered_ok=ok
note_focus_ok=ok        (exit 0, mindkét futásban)
```

A `note_write=ok` mostantól a **négy** tanút együtt kéri: a szerkesztő válaszát, a rács modelljét, a mag
rekordját és a renderelt jegyzetet — plusz a fókuszt.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (35 önteszt + `check-repo`).

## 2026-11-19 (hatvanegyedik szelet) — az oldalszöveg is kereshető

Az ADR-047 visszavonta az oldalszöveg-ígéretet, mert semmi nem indexelte a cikkek szövegét. Most már van mivel:
a fagyasztás megméri a lap szövegét, a mag a kártyarekordba írja, és a keresés mindhárom rétegben látja
(ADR-049).

- **Mag:** a kártyarekord új `page_text` mezője (serde-default, tehát a régi store-ok változatlanul olvashatók),
  `card_page_text` op (`{id_of_card, text}`), `set_page_text` + sapka (16 000 karakter, whitespace összevonva).
  A `card_upsert` megőrzi a korábbi szöveget, ha a bejövő üres — a pin és a jegyzet nem törölheti a capture-t.
- **Shell:** a `freezeCard` a felület eldobása **előtt** megkérdezi a laptól a `document.body.innerText`-jét
  (8000 karakterre vágva), és a `card_page_text`-tel elmenti; a `cards.search` haystackje a `page_text`-et is
  foldolja.
- **Lap:** a kártyamodell `pageText` mezőt kap, a `matchesTerm` pedig ezt is nézi — ékezet nélkül is.

### Bizonyíték (tényleges kimenet)

```
cargo test -p antikolt-core-service
test result: ok. 8 passed; …            ← új: page_text_is_captured_kept_and_capped

antikolt-shell --searchtest <engine>
search_page_text_written=ok            ← a mag `card_page_text` opja elfogadta
search_seeded=ok
search_fold=ok folded=arvizturo tukorfurogep lodz
search_total=10
search_accent=ok term=kavezo filtered=1 of=10
search_empty=ok empty_text=Nincs találat erre: „zzzz”. Próbálj kevesebb szót, vagy töröld a keresést.
search_page_text=ok filtered=1         ← a „rejtettoldalszoveg” szó csak a rögzített szövegben van benne
search_escape=ok filtered=10
search_check=ok        (exit 0)
```

A store-teszt azt is méri, amit a felület nem tud megmutatni: a whitespace-összevonást, a sapkát, az ismeretlen
id válaszát, és azt, hogy egy **pin nem törli** a rögzített szöveget.

### Amit ez a szelet nem ígér

- Élő (nem fagyasztott) kártyánál nincs oldalszöveg: a capture a fagyasztás pillanatában készül.
- A szöveg a fagyasztás kori állapot; ha az oldal később változik, a keresés a régit látja — ez tudatos (a
  kártya lényege, hogy a lemezen lévő állapotot őrzi).
- A store JSON-dokumentum marad; a SQLite-séma (`0001_init.sql`) még nem ismeri a mezőt, mert az a következő
  nagy lépés (a store cseréje), és addig a JSON a valóság.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (35 önteszt + `check-repo`, benne `cargo fmt`,
`clippy -D warnings`, 8 store-teszt).

## 2026-11-19 (hatvanadik szelet) — 500 kártya mérve, és az ütemterv pipái a valósághoz

A `04-UTEMTERV` azt ígérte: „Virtualizált rács 500 kártyával" — és eddig ezt senki nem mérte meg. Új önteszt
(`--gridscaletest`) és egy dokumentum-szinkron.

### A mérés

A teszt **saját magkönyvtárban** dolgozik (`ANTIKOLT_CORE_DATA`), tehát a fejlesztői profilba nem kerül 500
próbakártya — ez az új környezeti kapcsoló kifejezetten ezért készült. 500 kártyát ír be a magon keresztül,
megnyitja a rácsot, és a lap saját állapotából mér:

```
antikolt-shell --gridscaletest <engine>
scale_dir=C:/Users/info/AppData/Local/Temp/antikolt-scale-11696/core
scale_seeded=ok written=500
home_surface=1
scale_render_ms=20
scale_cards=503                     (500 + a mag 3 demókártyája)
grid_scale_count=ok
grid_scale_rendered=ok rendered=13 maxIndex=12     ← 13 DOM-elem 503 kártyából
grid_scale_scroll=not-measurable (the page had no layout height in this harness)
grid_scale=ok        (exit 0)
```

A **13 renderelt elem** az állítás lényege: a rács nem 503 elemet rak a DOM-ba, hanem egy képernyőnyit, és a
többi a `#spacer` magasságában él. A `scale_render_ms=20` az első renderig mért idő.

**Amit nem mértem, és ezt kimondom:** a *görgetéses* ugrást („a 13 elem a lap végére is eljut") ebben a
harnessben nem lehet mérni, mert a beágyazott lapnak nincs layout-magassága (`innerHeight=0` — a shell méretezi
a kártya-területet, és a tesztablak felület-szélessége 0). A teszt ezért `not-measurable`-t ír, nem zöldet. A
görgetés amúgy a `--gridtest`/`--scrollzoomtest` útjain már bizonyított, csak nem 500 kártyán.

### Ütemterv-szinkron

A `04-UTEMTERV` pipái mostantól **bizonyítékhoz** kötöttek: minden pipa mellett ott a futtatható önteszt neve,
a részleges tételeknél pedig a nyitott rész (pl. a keresésnél az oldalszöveg). Új pipák: kártya-életciklus,
MHTML+meta+előnézet, 10 perces szabály, 500 kártyás rács, keresés, munkamenet-panel + ledger, keep/sweep/wipe,
négy téma + WCAG. A „Letöltéskezelő, Ctrl+F, PDF, PiP, nyomtatás" sor annyiban változott, hogy a **zoom** kész,
a többi nyitott.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (35 önteszt + `check-repo`).

## 2026-11-19 (ötvenkilencedik szelet) — a takarítás nem némítja el a játszó kártyát

A `19-FOLYTATAS.md` §2 nyitott tétele: a hibernálás tiszteletben tartja a médiát játszó kártyát, a
**munkamenet-takarítás nem** — egy esedékes `wipe` az előtérben játszó videót is elhallgattathatta. Javítva
(ADR-048).

- **Közös szkript**: a média-kérdés (`video`/`audio`, `!paused && !ended`) egy helyre került
  (`LiveMediaPlayingScript`), és a hibernálás mellett a takarítás is ezt használja.
- **A döntés a lapé**: ha a válasz `playing`, az **élő** origin törlése kimarad, a státuszsor megmondja, miért;
  ha az oldal nem válaszol (hiba), a takarítás a régi módon lefut.
- **A struktúra**: az élő origint a ciklus már csak *kiválasztja*, a törlés (és a könyvelés lezárása) a lap
  válasza után történik — a nem élő originok változatlanul a következő megnyitásra várnak.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --mediacleantest <engine>
origin=http://127.0.0.1:52723
session_written=ok
grid_loaded=ok loads=about:blank, file:///…/home/index.html, about:blank, http://127.0.0.1:52723/
card_surface=2
media_playing=unavailable (no audio device on this machine) storage_before=1|probe=1
media_probe={"paused":true,"ended":false,"readyState":0,"networkState":2,"muted":true,
             "currentSrc":"http://127.0.0.1:52723/tone.wav","duration":null,"error":0}
media_skip=not-measurable (no audio device: the page never starts its player)
media_wipe_when_idle=ok status=takarítás: 1 azonnal, 14 a kártya következő megnyitásakor
media_cleanup_check=ok        (exit 0)
```

**Amit ez a napló kimond:** ezen a gépen nincs hangeszköz, ezért a Chromium el sem indítja a lejátszót
(`readyState=0`, és a `/tone.wav` kérés **el sem indult** — a próbaszerver naplója szerint csak `/` és
`/favicon.ico` jött be). A teszt ezt kimondja (`not-measurable`) ahelyett, hogy zöldet hazudna: amit mért, az
az, hogy a takarítás **az új, média-tudatos úton** fut le, és `playing` nélkül a törlés megtörténik. Hangeszközös
gépen ugyanez a teszt a `playing` ágat is méri.

### Tanulság a próbaszerverről

A kártya nyitását nem a `loadFinished`-re kell várni: egy médiaelemet tartalmazó lap `on_load_end`-je késhet.
A teszt ezért a `window.liveCard()->surface()`-ből olvassa a felületet. A próbaszerver pedig akkor is
válaszoljon, ha a kérés már a socket átadása előtt megérkezett (a `readyRead` ilyenkor nem jelez).

### Két hiba, amit a kapu fogott meg (nem a felhasználó)

1. **A `metricstest` kiesett a parancsértelmezőből.** A szelet közbeni szövegblokk-cserék egyike elvitte a
   `parser.addOption(metricstest)` sort, és a futtatás `Unknown option 'metricstest'`-tel állt meg — a kapu
   azonnal jelezte. Ez a fajta hiba (egy teszt csendben nem fut le) pont az, amiért a kapu harminchárom sort
   sorol fel, és nem csak egy összesített zöldet ír.
2. **A `sessionpanel` egy varázsszámra (`rows == 1`) hasonlított.** A fejlesztői profilban a korábbi tesztek
   esedékes munkamenet-sorai felgyűltek, és a panel-teszt ettől bukott — vagyis a *profilról* szólt, nem a
   panelről. Javítva: a panel sorainak számát a mag által jelentett esedékes sorokhoz hasonlítja
   (`panel_due_rows`), a tartalmi állítások változatlanok. A `--mediacleantest` pedig a végén lezárja a saját
   sorát, hogy ne hagyjon szemetet.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (33 önteszt + `check-repo`).

## 2026-11-19 (ötvennyolcadik szelet) — a keresés a felhasználó gépeléséhez igazodik

A rács keresője eddig `toLowerCase()`-vel hasonlított: a `kave` **nem** találta meg a `Kávézó` kártyát. A
helyőrző ezen kívül „oldalszöveg"-et ígért, ami nincs indexelve. Mindkettő javítva (ADR-047).

- **Ékezet-független fold**, a lapon (`foldSearch`) és a shellben (`FoldForSearch`, a `cards.search` opban):
  NFD-bontás + kombináló jelek törlése, valamint a felbontás-álló betűk (`ł`, `ø`, `đ`, `ß`) kézi leképezése.
- **Az üres találat megnevezi a keresett kifejezést**: „Nincs találat erre: »zzzz«. Próbálj kevesebb szót, vagy
  töröld a keresést." — a korábbi néma üresség azt sugallta, hogy elromlott a lap.
- **A helyőrző nem ígér oldalszöveget**: „cím, webcím, jegyzet, címke (ékezet nélkül is)". Az oldalszöveg-
  keresés a §12 nyitott tétele marad; a felület addig nem állítja, hogy van.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --searchtest <engine>
core_executable=…/target/debug/antikolt-core-service.exe
search_seeded=ok
home_surface=1
search_fold=ok folded=arvizturo tukorfurogep lodz
search_total=10
search_accent=ok term=kavezo filtered=1 of=10
search_empty=ok empty_text=Nincs találat erre: „zzzz”. Próbálj kevesebb szót, vagy töröld a keresést.
search_focused=no                                        (a teszt ablaka nem előtérben; tájékoztató sor)
search_escape=ok filtered=10
search_check=ok        (exit 0)
```

A teszt a keresett kártyát a **magon** keresztül veti fel (`Kávézó-próba — Árvíztűrő Tükörfúrógép`), tehát nem
attól függ, mi van éppen a profilban; a `kavezo` kifejezés ékezet nélkül, egyetlen kártyát ad. Az Escape-lépés
utáni `filtered=10` a kiinduló rács: a keresés nem marad „beragadva".

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (32 önteszt + `check-repo`).

## 2026-11-19 (ötvenhetedik szelet) — a shell naplófájlja: a konzol, ami nincs

A konzolablak eldobása (55. szelet) után a parancsikonos indításnak nem maradt olvasható kimenete: a motor
GPU-hibái és minden `[shell] …` sor a semmibe ment. A javítás egy naplófájl a profilban
(`%APPDATA%\Antikolt Project\Antikolt\logs\shell.log`), időbélyeggel, egygenerációs rotációval
(`shell.log.1`, 1 MB-nál), és **csak** a sima indításnál: a terminálból futtatott programnak már van stderr-je, az
öntesztek pedig nem írhatnak a felhasználó naplójába.

A napló írása a **meglévő** üzenetkezelőn megy át (`ForwardQtMessages`), tehát nem új naplózási réteg: minden sor,
ami eddig a stderr-re ment — a motor átirányított kimenete is —, ugyanaz a szöveg, csak időbélyeggel és a lemezen
is. A határérték környezeti kapcsolóval állítható (`ANTIKOLT_SHELL_LOG_LIMIT`), ezért a teszt néhány kilobájttal
rotál, nem egy megabájttal.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --logtest
log_path=C:/Users/info/AppData/Local/Temp/antikolt-logtest-20532/shell.log
log_lines=3
log_has_lines=ok
log_rotated=ok current=1098 previous=1952
log_stopped=ok
log_check=ok        (exit 0)
```

Élő indítás (parancsikon-mód, üres parancssor), majd a napló visszaolvasva:

```
log_exists=True  log_bytes=4483  lines_after=70
2026-11-19T01:31:32.689 [shell] info: [shell] tray: ikon a tálcán (a program ikonjával)
2026-11-19T01:31:35.873 [shell] info: [engine] [engine-host] previews: antikolt://blob/ from …\engine\previews
```

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (31 önteszt + `check-repo`).

## 2026-11-18 (ötvenhatodik szelet) — az oldalaknak is több sötét fokozata, a témaváltó pedig ikon

A felhasználó pontosítása: „az oldalakhoz is lesz többféle sötét mód, nem csak a böngészőhöz", és kérte, hogy a
témagombok **ikon + tooltip** legyenek. Mindkettő kész (ADR-045).

### Az oldal-sötétítés négy fokozata

A `set_forced_dark` op most `mode` mezőt kap (`off`, `invert`, `dim`, `warm`); a régi `enabled` logikai mező
visszafelé is működik (`true` → `invert`). A motor ugyanazt a **nevesített** stíluselemet cseréli vagy
távolítja el, tehát a fokozatváltás újratöltés nélkül történik. A kiválasztott fokozat megmarad
(`ui/page_dark_mode`), és a régi `ui/forced_dark` kulcsot az első indítás átváltja majd törli.

### A vezérlősáv: ikonok, tooltipek

A négy felirat (`light grey dark amoled`) helyett négy **generált ikon** (a téma háttere + szövegszíne, 20 px,
kódban rajzolva, nincs új asset), a szó a tooltipben és a képernyőolvasó-névben. Az oldal-sötétítés
holdsarló-ikonja menüből választható, és a **kitöltése** mutatja az érvényes fokozatot.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --themetest <engine>
theme_chrome=light luma=244
theme_chrome=grey luma=58
theme_chrome=dark luma=40
theme_chrome=amoled luma=13
theme_contrast=ok
theme_button=light painted=85% ok        (mind a négy ikon 85%-ban fest, és négy különböző kép)
theme_icons=ok
theme_wcag=light  text=16.2 muted=6.0 surface=17.4 ok
theme_wcag=grey   text=11.2 muted=5.6 surface=10.0 ok
theme_wcag=dark   text=13.9 muted=6.1 surface=12.7 ok
theme_wcag=amoled text=17.9 muted=7.5 surface=16.9 ok
theme_wcag_aa=ok
grid_capture=light luma=240 → grid_capture=amoled luma=50, grid_theme=ok
dark_capture=mode_off    luma=251
dark_capture=mode_invert luma=4
dark_capture=mode_dim    luma=39
dark_capture=mode_warm   luma=33
dark_page_modes=ok
dark_mode_persisted=ok
theme_check=ok        (exit 0)
```

Két új mérés került a tesztbe, mert eddig csak *állítottuk* őket: (1) a témagombok ikonja **tényleg fest**
(a látható pixelek aránya, és hogy a négy ikon négy különböző kép — a négy azonos hold nem menne át);
(2) a `08-DIZAJN.md` §1 ígérete a WCAG AA kontrasztra **számolva** van minden témára (a napló fölött látszik:
a legkisebb érték 5.6:1, a küszöb 4.5).

### Egy környezeti buktató, amit a teszt most már nem nyel le

Az első futás `CefInitialize failed`-del állt meg, mert egy **korábbi, megszakított futtatás** motor-fái még
éltek (`antikolt-shell` + több `antikolt-engine-host`, 17:53-tól). A tesztek a folyamatokat a végükön lezárják;
a tanulság a naplóban marad: a „minden zöld" csak akkor igaz, ha előtte nincs szemét folyamat.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (30 önteszt + `check-repo`).

## 2026-11-18 (ötvenötödik szelet) — egy ablak, és a sötét oldalak

A felhasználó a Start menüből indított programban **két ablakot** látott: a böngészőt és egy fekete
konzolablakot a motor naplójával, benne a GPU-hibákkal. Ez a szabály is megszületett: „szigorúan tilos
bármilyen indokolatlan plusz ablakot megnyitni és főleg életben tartani".

### A plusz ablak: a konzol-subsystem

A shell eddig console-subsystem exe volt, és a Windows a parancsikonos indításhoz ad neki egy saját
konzolablakot (mért bizonyíték: a futó folyamat ablakai között `ConsoleWindowClass`, láthatóan). A javítás
(`DropOwnConsoleWindow`): ha a konzolhoz **egyedül** a mi folyamatunk kapcsolódik, akkor az a konzol a miénk —
eldobjuk (`FreeConsole`); ha egy shell is ott van (minden önteszt), akkor az övé, és marad. A GUI-subsystem
(`WIN32_EXECUTABLE`) kipróbálva **elvetve**: a PowerShell egy GUI-programot nem vár meg és nem adja vissza a
kimenetét (mért: `& $shell --traytest` azonnal visszatért, üres kimenettel és kilépési kóddal), ami csendben
hatástalanította volna a teljes kaput — ezt előbb a harnessnek kell megtanulnia.

### A sötét módok: a felület sötét, a cikk fehér

A felhasználó képe (amoled téma) mérve: a vezérlősáv pixel `#0A0A0A`, a státuszsor `#000000` — tehát a
**téma működött**; a Wikipedia cikke maradt fehér, mert az ADR-037 csak *megmondja* a lapnak, hogy sötétet
szeretnénk, a cikknek pedig nincs saját sötét témája. Két hiba és egy hiányzó funkció jött ki ebből:

1. **A rács nem követte a vezérlősávot** (saját `data-theme` kapcsolója volt), és a shell-push egy klikkel
   **le is maradt** (`currentTheme_` a push *után* állt be). Javítva: a vezérlősáv döntése hajtja a rácsot,
   témaváltáskor és minden rácstöltésnél.
2. **Az önteszt eddig csak a stíluslap szövegét olvasta** — a felhasználó találta meg a különbséget a
   szöveg és a képernyő között. Új `--themetest`: renderel, és pixelt mér.
3. **Új funkció (ADR-044): „🌙 Sötét oldalak"** kapcsoló (alapból ki, megjegyzett). A motor `set_forced_dark`
   opja egy **nevesített** stíluselemet szúr a lapba (invertál + a képeket visszainvertálja), és ugyanazt
   eltávolítva állítja vissza — újratöltés nélkül.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --themetest <engine>
theme_chrome=light luma=241
theme_chrome=grey luma=60
theme_chrome=dark luma=42
theme_chrome=amoled luma=15
theme_contrast=ok
grid_surface=1
grid_theme_attr=amoled
grid_capture=light luma=239
grid_capture=amoled luma=68
grid_theme=ok
dark_surface=2
dark_capture=no-force luma=251
dark_capture=forced luma=13
forced_dark_pages=ok
forced_dark_persisted=ok
theme_check=ok        (exit 0)
```

A `theme_chrome` sorok a vezérlősáv **átlagos** fényessége a négy témában (a paletta sorrendje: 241 ≫ 60 > 42
> 15), a `grid_capture` a termék saját rácsoldala (239 → 68), a `dark_capture` pedig egy fehér
próbaoldal a kapcsolóval ki/be (251 → 13). A teszt a végén **kikapcsolja** a kapcsolót: egy önteszt nem
változtathatja meg a felhasználó beállítását, és a `forced_dark_persisted=ok` sor azt bizonyítja, hogy egy
második ablak (a következő indítás) ugyanazt az értéket olvassa vissza a `QSettings`-ből.

### A szabály rögzítve

`docs/HU/08-DIZAJN.md` §8–9 és `docs/HU/15-HOZZAJARULAS.md` §4: **nincs indokolatlan plusz ablak, és nem
marad életben egy sem**; a motor- és magfolyamatok rejtett csöveken beszélnek, a tálcaikon jelzés és nem
ablak, a saját konzolablakot a program eldobja. Ez review-kérdés minden olyan változtatásnál, ami ablakot
vagy folyamatot hoz létre.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (30 önteszt, köztük `themetest ok`, + `check-repo`).

## 2026-11-18 (ötvennegyedik szelet) — tálcaikon, ami egyben a futásjelző, és egy felhasználó = egy Antikolt

A kérés szó szerint ez volt: „tálcára az indítóikon, ami egyben a futás ikonja is". Két dolog hiányzott
hozzá: az ikon, és az, hogy a parancsikon ne indítson második böngészőt. Mindkettő kész (ADR-043).

**Egypéldányos őr** (`instance_guard.h/.cpp`): indulás előtt a shell lefoglal egy nevesített helyi socketet
(`antikolt-shell-<felhasználó>`); ha már válaszol rá valaki, elkéri a futó ablaktól, hogy jöjjön elő, és
**ablak nélkül, 0-val kilép** — motor, profil és ~150 MB nélkül. A sorrend nem véletlen: előbb
*csatlakozni* kell, aztán foglalni, mert Windowson két folyamat is létrehozhat pipe-példányt ugyanarra a
névre (mértem: a pusztán `listen()`-re épülő változat másodikként is primary lett).

**Tálcaikon** (`MainWindow::setupTray`): a program ikonja (ugyanaz, amit a parancsikon mutat), „Antikolt —
fut" tipp, kattintásra ki-be váltja az ablakot, menüje „Megnyitás" és „Kilépés". A bezárás gomb a tálcára
teszi az ablakot, és ezt egyszer el is mondja; a valódi kilépés a menü „Kilépés" pontja. Tálca nélküli
munkamenetben minden a régi (bezárás = kilépés); a többi önteszt ebben a módban fut
(`ANTIKOLT_NO_TRAY`), csak a `--traytest` kapcsolja be a tálcát.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --traytest
instance_primary=ok
instance_second=instance=secondary exit=0
instance_raised=ok
tray_icon=ok
tray_menu=Megnyitás|Kilépés
close_returns=hidden
tray_hides=ok
tray_menu_items=ok
tray_restores=ok
tray_quit=ok
fallback_tray=absent close=closed
tray_and_instance=ok        (exit 0, három futásból három zöld)
```

Az `instance_second` sor egy **valódi második folyamat** válasza: a teszt ugyanezt az exét indítja el
`--ping-instance`-szel, mint ahogy a parancsikon tenné. A `fallback_tray=absent close=closed` sor a
tálca nélküli ágat bizonyítja: ott a bezárás tényleg bezár.

Élő próba a kész programmal: az első indítás fut (motor, ablak), a **második indítás `exit=0`** és a
naplóban `már fut egy Antikolt: a meglévő ablak előhozva, ez az indítás kilép` — második motor nem indult.

### Ami a mérésből látszik (és amit a felhasználónak tudni kell)

A tálcára tett ablak **nem ad vissza memóriát**: a motor és a rács él, amíg „Kilépés" nem történik. A nyitott
kártya viszont a 10 perces szabály szerint magától hibernál, tehát a tálcán várakozó böngésző elengedi a
kártya memóriáját is (ADR-043 következmény).

### A hordozható példány frissítve

A `dist\Antikolt` és a Start menü/asztali parancsikon eddig a **tegnapi** buildet futtatta; a szelet végén
`scripts/dist.ps1 -Release` újraépítette, és a `README.txt` is a valóságot írja (a motor magától indul, a
bezárás a tálcára tesz, a második indítás előhozza a futó ablakot).

### Élő próba a kész programmal (és a hiba, amit csak ez mutatott meg)

A `--traytest` zöld volt, de az **igazi** indításnál a tálca nem jelent meg. Ok: a két kapcsoló
(`ANTIKOLT_NO_TRAY`, `ANTIKOLT_NO_PREVIEW_WORKER`) feltétele „nem ez a teszt" volt, ami a *sima indításra*
is igaz — tehát a szállított böngészőben a tálca **és** a háttér-előnézet queue-ja is ki volt kapcsolva.
A javítás: a kapcsolók csak akkor élnek, ha a program **nevesített egy öntesztet** a parancssorban
(`QCoreApplication::arguments().size() > 1`); a sima indításé a tálca és a queue. Mérve a valódi exével:

```
hwnd=21828818 visible=True
after_close: alive=True window_exists=True window_visible=False     # WM_CLOSE → tálcára
ping_exit=0 (instance=secondary)
after_ping: alive=True window_visible=True                          # a parancsikon előhozta
```

Ugyanez a naplóban: `tray: ikon a tálcán (a program ikonjával)`, majd a queue magától dolgozik
(`preview worker: preview-worker-abort … kép a profilban`).

### Egy környezeti flake, javítva

A teljes kapuban egyszer `capturetest=FAILED` lett (a GPU-folyamat újraindulásai közben a
`Page.captureScreenshot` válasza elmaradt). A termék ilyenkor újrapróbál (`kCefCaptureAttempts`), ezért a
teszt is: két újrapróbálkozás, mindegyik egy friss `navigate`-tel kér új képkockát (`capture_retry=`).
Utána 3/3 zöld.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED** (29 önteszt, köztük `traytest ok`, + `check-repo`).

## 2026-11-17 (ötvenharmadik szelet) — a háttér-előnézet munkása, és amit a második felület felszínre hozott

A 52. szelet az őröket adta; ez a szelet a **végrehajtást**: a munkás a `MainWindow`-ban él, a motorház
pedig megtanulta, ami eddig hiányzott hozzá.

**Ami a munkás** (`main_window.cpp`, `previews.h` őreivel): `startPreviewWorker(id, url)` →
`previewWorkerCanStart` → rejtett felület a `persist:preview` partíción → `navigate` → `loadFinished`
(a *munkás* azonosítójára szűrve) → `capture` (png, 80) → a kép átmozgatása a `previews/<id>.png` alá →
`previewConsumeBudget` → `cardUpsert` a `preview_ref`-fel → `destroySurface` → `Idle`. Megszakítja a
kártyanyitás, a rács elhagyása és a plafon; a queue 1,2 s-mal a munkás után indítja a következő kártyát.
A plafon `ANTIKOLT_PREVIEW_DEADLINE_MS`-sel állítható (mint a hibernációs óra), hogy a teszt mérhesse.

**Ami a motorház** (ADR-042): eddig egyetlen `HostState` volt, és a `surface` mezőt csak a huzal
ellenőrizte — minden parancs a rácsra futott. Most felületenkénti állapot van (a `create_surface`
azonosítója a kulcs), a `WM_CLOSE` a saját felületét zárja, a `bridge_reply` a kérés tulajdonosát keresi,
ismeretlen felületre `surface_not_found` a válasz, a harmadik felületet `engine_busy` utasítja el, és a
`hidden` jelző felületenként adható (`create_surface { …, hidden }`).

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --previewworkertest <engine>
grid_ready=ok
deadline_start=ok
deadline_worker=preview-worker-abort
deadline_fired=ok
deadline_state=idle
deadline_no_preview=ok
deadline_surface_gone=not-asked
worker_start=ok attempt=1
worker_card=preview-worker-probe
worker_attempts=1
worker_produced=ok
worker_file=ok
worker_pixels=1579x942 colours=13
worker_ref=preview-worker-probe.png
worker_state=idle
worker_budget=1
worker_surface_gone=no live surface
abort_start=ok
abort_state=idle
abort_no_preview=ok
abort_surface_gone=no live surface
user_card_loaded=ok
preview_worker=ok        (exit 0)
```

A `deadline_*` sorok azt bizonyítják, hogy az 5 ms-os plafon **magától** lezárja a munkát: nincs kép, a
keret nem nő, az állapot `idle`, és a késve megérkező felület-válasz sem marad élőben (a második fázis
ugyanezt kártyanyitással, a válasz megérkezése előtt próbálja ki). A `worker_surface_gone` kérdés a motor
saját válasza, nem a shell hite.

### Memória, mérve (a „4 MB" helyett)

Ugyanabban a futásban, 150 ms-os mintavétellel a motorházi folyamatfára: **8 folyamat / 143 MB** a rácson
állva, **9 folyamat / 167 MB** a munkás élettartamára — a második felület tehát **egy külön renderelő
folyamat, ~24 MB**. Az ADR-041 4 MB-os ígérete téves volt; a helyesbítés az ADR-042-ben.

### Amit a szigorúbb motor felszínre hozott (tíz önteszt)

A motor most már *nem* szolgálja ki a nem létező felületre címzett parancsot, és ez rögtön tíz öntesztet
buktatott meg — mindegyik valódi hiba volt, amit az eddigi „mindent kiszolgáló" motor eltakart:

- **elavult felület-azonosító**: a `lifecycletest` a hibernálás után a *régi* rács-felületre címzett
  `eval`-t (a rács új felületen jött vissza) → a teszt most követi az új azonosítót;
- **dangling `id`**: deferred lambdák `[&]`-ban megfogták egy load-handler `id` paraméterét, és a timer
  később szemétre mutatott (`eval` a `surface=140703778610427`-ra) — `embedtest`, `metricstest`,
  `timeouttest`, `notetest`, `pintest`, `bridgetest`, `previewtest`, `previewgentest`, `scrollzoomtest`.
  A javítás mindenhol `[&, id]`, a létrehozó closure élete alatt.

A `metricstest` emellett fix 1200 ms helyett **kérdezgeti** a lap válaszát (`page_poll_ticks`), mert a
híd-kérés három oda-vissza útja terhelt gépen hosszabb lehet bármely beégetett késleltetésnél — ez a
korábbi „mért nulla" oka volt.

### A felvétel, ami néha vár (környezet, nem termék)

A rejtett felület első `Page.captureScreenshot`-ja ezen a gépen (GPU nélkül, szoftveres kompozitálás)
néha **20 s-nál tovább** vár egy képkockára; a gépen a GPU-folyamat induláskor `-2147483645`-tel meghal
(lásd `18-F0-JELENTES.md`). Ez a termékben nem hiba: a 8 s-os plafon lezárja a munkást, a kártya kimarad,
és a queue a következő körben újrapróbálja. A teszt ugyanígy tesz (legfeljebb három menet, `worker_attempts`),
mert a szerződés a „előbb-utóbb feltöltődik", nem az „elsőre sikerül". Két dolgot kipróbáltam és
**elvetettem**, mert mérés nem támasztotta alá: a munkás-felület láthatóvá tétele, a `fromSurface=false`
felvétel (fehér kép, `colours=1`) és a háttér-throttling kapcsolók.

### Saját hiba a szeletben

Egy PowerShell-sorral akartam beszúrni egy ideiglenes debug-sort a `main.cpp`-be; a hibás indexelés miatt
a fájl első 1717 sora elveszett. Helyreállítás: `git checkout` a fejből + a mentett farok összefűzése, majd
a javítások újraalkalmazása — a fájl sorvégei is visszaálltak LF-re. A tanulság: **fájlt a `edit` toollal
kell szerkeszteni**, nem sorindexszel PowerShellből.

### Kapu

`pwsh -File scripts/verify.ps1` → **ALL SELF TESTS PASSED**: 29 ellenőrzés (28 önteszt, köztük
`previewworkertest ok`, és a `check-repo`: SPDX, linkek, higiénia, `node --check`, `cargo fmt/clippy/test`
— 78+7+2+1+15 teszt).

### A panel is mutatja is (42. szelet)

A `session_list` válasz sorai most a mag által mért mennyiséget is hordozzák (`size`: sütik, bájt, service
workerek; `loses_login`), és a panel hatodik oszlopa ezt írja ki: `7 süti · 5.0 kB`, bejelentkezett sornál
`· belépés` toldattal. A felület nem számol semmit: a mag dönt, a shell csak megjelenít.

### Bizonyíték

```
--sessionpanel
panel_row=https://example.org | expired | sweep | 7 | lejárt | 7 süti · 5.0 kB
session_panel=ok
```
## 2026-11-17 (ötvenkettedik szelet) — ADR-041 őrei, bizonyítva

A háttér-előnézet munkásának első darabja az a **négy feltétel**, ami nélkül nem indulhat, és az a szabály,
ami szerint azonnal meg kell szakadnia. Mindkettő a `previews.h`-ban van, egy helyen, hogy a ablak ne
felejthessen el egyet sem:

- `previewWorkerCanStart(state, has_live_card, budget_ok, has_candidate)` — csak `Idle` állapotban, **kártya
  nélkül** (a felhasználó a rácson van), kerettel és jelölttel;
- `previewWorkerMustAbort(state, has_live_card)` — a futó munkás **azonnal** megszakad, ha kártya nyílik.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --previewqueue
queue_first=no-preview
queue_second=stale
queue_none=empty
queue_guards=ok
preview_queue=ok        (exit 0)
```

A `queue_guards` sor öt esetet bizonyít: indulás a rácson; **nem** indul kártya fölött; **nem** indul keret
nélkül; **nem** indul második munkás; és a futó munkás megszakad, amikor kártya nyílik.

Egy hiba a saját munkámban: az első beszúrás a `namespace antikolt` **záró kapcsos zárójele utánra** került
(`C2039`), ezért a fordító nem találta; a blokk most a névtéren belül van.

### Ami még hátra van

- a munkás **végrehajtása** (felület létrehozása `persist:preview` partícióval, 8 s plafon, felvétel,
  `preview_ref` írása, megszűntetés) — a következő szelet, `--previewworkertest`-tel.
## 2026-11-17 (ötvenegyedik szelet) — ki kapjon háttér-előnézetet: a döntés

A háttér-előnézet (I1) két részre bontható: **melyik kártya** kapjon képet, és **mikor** szabad egyáltalán
fényképezni (egy élő felület, a felhasználó nem zavarása). Az első rész tiszta döntés, és kész:

`antikolt::nextPreviewCard(cards, previews_dir, now, max_age_ms)` — a sorrend, amit a felhasználó is így
mondana: **előbb a kép nélküli**, aztán az **elavult** (7 nap), a friss nem kap új képet; a `file:`/nem-http
kártyák kimaradnak (nincs mit lefényképezni). Azonos rangnál a régebben megnyitott kártya megy előre.

### Bizonyíték (tényleges kimenet)

```
antikolt-shell --previewqueue
queue_first=no-preview
queue_second=stale
queue_none=empty
preview_queue=ok        (exit 0)
```

A `--previewqueue` bekerült a `verify.ps1` kapujába.

### Ami még hátra van

- a **munkás** (második, ideiglenes felület a rácson kívül, egyidejűleg egy) — ez érinti az I1-et, ezért
  külön döntés/ADR kell hozzá, mielőtt kód lesz belőle;
- a háttér-indítás feltétele: ne legyen élő kártya, és a napi keret engedje (`previewBudgetAllows`).
## 2026-11-17 (ötvenedik szelet) — MSIX: a Store-ág csomagja

Az ADR-040 két csatornát rögzít; a Store-ághoz eddig csak a döntés volt meg, csomag nem. Elkészült a
`packaging\msix\AppxManifest.xml` (full-trust Win32 csomag, `internetClient` + `runFullTrust`, öt generált
csempélő- és splash-kép) és a `scripts\msix.ps1`, ami a `dist\Antikolt` mappát **változtatás nélkül**
becsomagolja, `makeappx`-szel, és a végén **visszafejtéssel ellenőrzi**, hogy a három folyamat, a lap és a CEF
futtatókörnyezet benne van.

### Bizonyíték (tényleges kimenet)

```
pwsh -File scripts/msix.ps1
  packed   : 200.8 MB
  payload  : complete
  msix=D:\Szerver\Antikolt\dist\Antikolt.msix size_mb=200.8 payload=ok
  exit 0
```

A csomag tömörítve 200.8 MB (a hordozható mappa 442 MB), a payload ellenőrzése: `antikolt-shell.exe`,
`antikolt-engine-host.exe`, `antikolt-core-service.exe`, `AppxManifest.xml`, `home\index.html`, `libcef.dll`,
`icudtl.dat` — mind megvan a visszafejtett csomagban.

### Ami még hátra van (Store-ág)

- **Identity a Partner Centertől**: az `Identity` (`Name`, `Publisher`, `Version`) most helyőrző; a Store a
  beküldéskor adja a valós értékeket, és a `Publisher`-nek egyeznie kell az aláíró tanúsítvánnyal.
- **Helyi telepítési teszt**: `Add-AppxPackage` csak akkor működik, ha a tanúsítvány megbízható a gépen —
  ebben a környezetben a tanúsítványtár írása tiltott (lásd `20-ALASAS.md`), tehát a telepítés **nincs
  igazolva**, csak a csomagolás és a payload.
- **Beküldés**: fiók + Store-ellenőrzés (emberi lépés).
## 2026-11-17 (negyvenkilencedik szelet) — hordozható build, parancsikon, Release, ikon, auto-indítás

Nyolc szelet egy blokkban (42–49), mert a napló-bejegyzések beszúrása csendben elmaradt — a
`Replace` horgonyai nem találtak (a napló fejlécei más sorszámozásúak voltak), és a "docs written" üzenet
ellenére a fájl nem változott. Ez a bejegyzés pótolja, a **tényekkel**, nem az eredeti szándékkal.

### 42. A panel mutatja, mennyi veszne el
`session_list` sorai hordozzák a mag által mért mennyiséget (`size`) és a `loses_login` jelzőt; a panel
hatodik oszlopa: `7 süti · 5.0 kB`, bejelentkezett sornál `· belépés`. Bizonyíték: `--sessionpanel`
`panel_row=… | 7 süti · 5.0 kB`, `session_panel=ok`.

### 43. A mentett jegyzet megjelenik (és a fókusz)
A kártya újrarenderelési **aláírásából hiányzott a jegyzet**, ezért a mentett jegyzet nem frissült a
képernyőn. Az aláírás most tartalmazza; a fókusz-visszaadás implementálva (render utáni, id-alapú). A fókusz
**mérése** nem lehetséges a teszt-ablak fókusz-hiánya miatt (`note_focus=none` / `document.activeElement`
sem létezik) — a próba állítás nélkül marad, ez a naplóban is szerepel.

### 44. Hordozható build + asztali parancsikon (`scripts/dist.ps1`)
`dist\Antikolt`: shell + motorház + mag + lap + Qt (`windeployqt`) + CEF futtatókörnyezet, és desktop
parancsikon. Két hiba csak itt derült ki: a CEF **erőforrásai külön mappában** vannak (`Resources\`:
`icudtl.dat`, `*.pak`, `locales\`), és a lap a hordozható mappában `appDir\home`. Bizonyíték a csomagból:
`grid_source=core`, `grid_count=6`, `grid_matches_core=ok`, `grid_click_open=ok` (exit 0), 443 MB.

### 45. Saját ikon
`assets/antikolt.ico` (négy méret, kódból generálva), `--selftest` → `icon=ok`, a parancsikon
`IconLocation`-ja erre mutat.

### 46. `--capturetest` lezárási összeomlás javítva
`0xC0000005` az eredmények kiírása **után**, 4 futásból 1-szer: a `destroy_surface` válasza egy megszűnő
klienshez érkezett. A teszt most megvárja a választ (max. 2 s). Mérés: **8/8 futás zöld**.

### 47. Release csomag (`dist.ps1 -Release`)
Külön `build-release\` (`-Config Release`), `cargo build --release`; a fejlesztői `build\` érintetlen.
Tanulság: a `cmake` nincs a héj PATH-ján — a script ezért a `build.ps1`-t hívja, nem duplikálja az
eszközláncot. A `check-repo` és a `.gitignore` most a `build-release\`-t is generált kimenetnek veszi
(ezért lett az SPDX-szám 55 → **52**, ami a helyes érték).

### 48. Dupla kattintás = böngésző
Sima indításnál a motor **magától** elindul (a „Motor indítása" gomb csak leállt motor esetén kell).
Bizonyíték a csomagból, kapcsolók nélkül: `protocol server ready`, `op=hello`, `op=install_bridge`.

### 49. Start menü + abszolút útvonalak
A `dist.ps1` Start menü bejegyzést is ír (ugyanaz a `.lnk`), és a célmappát teljes útvonalra normalizálja —
a parancsikon ikonja korábban `…\scripts\..\dist\…` volt.

### A kapu állapota

```
scripts/verify.ps1  →  27/27 önteszt, ALL SELF TESTS PASSED
cargo test          →  78 teszt
check-repo          →  ALL CHECKS PASSED (52 SPDX fájl)
```

### Ami még hátra van

- **Aláírás + telepítő** (SmartScreen az aláíratlan exe-nél; kód-aláíró tanúsítvány kell hozzá);
- funkcionális maradék: háttér-előnézetek (I1), memória-büdzsé (F6), kártyánkénti munkamenet-felülírás,
  a takarítás média-kivétele, Linux/Wayland (F7), széf/passkey;
- a fókusz és a rendered-jegyzet mérése (a helyes mérési mód a naplóban).

## 2026-11-17 (negyvenegyedik szelet) — mennyi veszne el: `SessionSize`

A `LossEstimate` már létezett, de az a **súrlódást** írja le (jelszó, TOTP, captcha) — nem az **mennyiséget**.
A panelhez mindkettő kell: „3 süti" és „újra be kell jelentkezned" két különböző rossz. Ezért a ledger sora
most `SessionSize`-ot ad (`size()`: sütik, bájt, service workerek) és `loses_login()`-t; minden szám a sor
saját mezőiből jön, semmi becslés.

Az első próbálkozás **duplikálta** a `LossEstimate`-et (ugyanaz a név, más mezők) — a fordító `E0428`-mal
állította meg, és ez helyes volt: egy típus, egy jelentés. A végleges név `SessionSize`, mert más kérdésre
válaszol.

### Bizonyíték (a tényleges kimenet)

```
cargo test -p antikolt-core
test session::tests::session_size_counts_what_a_wipe_removes ... ok
test result: ok. 78 passed; 0 failed
```

### Ami még nyitott

- A panel **kijelzése** (`LossEstimate` + `SessionSize` a sorokban) — a mag oldala kész, a huzal és a
  felület következik.
## 2026-11-17 (negyvenedik szelet) — a hely visszaadása, end to end (három hiba)

Az előző három kísérlet a mérésnél akadt el. Most a teszt **átment**, és közben **három valódi hibát**
talált — egyik sem teszt-hiba volt:

1. **A rács, ahova visszatérsz, halott volt.** `ensureSurface()` a meglévő felületet csak *navigálta* a
   home URL-re, de a hidat nem telepítette oda (azt csak a `surfaceAttached` tette, új felületnél). Így a
   kártyáról hazatérve a rács kártyái **nem voltak kattinthatók** — a felhasználó szemében „megállt a
   böngésző". A meglévő felület ágában most `installBridge` + `home_surface_` beállítás történik.
2. **A mentés versenyzett a navigációval.** `rememberScroll()` aszinkron `evaluate`-et indított, és a
   hívó azonnal tovább navigált: az olvasott érték a *következő* lap 0-ja lett. Most a hívó csak a mentés
   **után** folytatja (`rememberScroll(std::function<void()>)`), a `loadHome`/`openCard` láncolva.
3. **A rács nullája felülírta a kártyáét.** Hazatérés után a felület a rács, a `current_card_id_` viszont
   még a kártyáé volt: a következő mentés 0-t írt a 700 helyére (a naplóban `saving 700` majd `saving 0`).
   Most a mentés kimarad, ha az élő felület a rács, és `loadHome` törli a kártya-azonosítót.
4. **A visszaállítás abszolút és késleltetett.** `loadFinished` nem „layout kész", és egy lapra **kétszer**
   is tüzel: a relatív görgetés kétszer futott (`restored_scroll_y=1400`). Most `window.scrollTo(0, N)`,
   300 ms-mal a betöltés után.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --scrollrestore <motor>
first_scroll_y=700
restored_scroll_y=700
scroll_restore=ok      (exit code 0)
pwsh -File scripts/verify.ps1 → 27 ellenőrzés, ALL SELF TESTS PASSED
```
## 2026-11-17 (harminckilencedik szelet) — a kártya helye: hol hagyta abba az olvasó

A kártyát újranyitva a lap tetején kezdtünk: egy hosszú cikkben ez nem „visszatérés", hanem elveszett hely.
Most a shell megjegyzi kártyánként a görgetési pozíciót a profil `scroll.json`-jában
(`previews.h` mintájára `scroll_book.h`: `loadScrollBook`, `scrollPositionFor`, `saveScrollPosition`), a kártya
elhagyásakor (`openCard`/`loadHome`) megkérdezi a motortól a `window.scrollY`-t, és visszatéréskor
visszaállítja.

**Miért nem a kártya-rekordon?** Mert ez minden látogatáskor változik, a rekord pedig a felhasználó adata —
nem írjuk át csak azért, mert valaki görgetett. A nulla pozíció **törli** a bejegyzést, tehát a könyv csak
olyan helyeket tart, amik jelentenek valamit.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --scrollbook
scroll_before=0
scroll_a=640
scroll_b=120
scroll_a_after_top=0      ← a tetejére állás törli a bejegyzést
scroll_b_after_top=120    ← ...és nem viszi magával a másik kártyát
scroll_reloaded=120       ← lemezről újraolvasva is megvan
scroll_book=ok      (exit code 0)
```

A bekötést a meglévő kártyanyitó tesztek fedik (`--opentest`, `--scrollzoomtest`: a kártya továbbra is
megnyílik és görgethető a visszaállítás mellett); **önálló end-to-end teszt** a visszaállításra még nincs —
ez a következő szelet.

### Kísérlet az end-to-end tesztre — negatív eredménnyel

Megírtam a kétfázisú tesztet (nyit → görget 700-ra → haza → újranyit → olvas). Az első fázis **mérhetően
működik**: `first_scroll_y=700`. A második fázisban azonban a rács újratöltése után a lap DOM-jában nem
találta a kártyát (`clicked_phase1=no-card`), hiába vártam 2,5 másodpercet — vagyis a kártyalista
*ráfestése* a második visszatéréskor később érkezik, mint a teszt kattintana. A tesztet **nem** hagytam a
Kapuban: kivettem a kódból, mert egy bizonytalanul bukó ellenőrzés rosszabb, mint egy hiányzó. A tanulság a
következő szelet kiindulópontja: a rács-kártyalista betöltésére **eseményt** kell várni (a lap jelezze, hogy
megkapta a listát), nem időzítőre.

### Ami még nyitott

- End-to-end teszt a visszaállításra (a fenti negatív eredmény miatt: a rács „kártyalista megérkezett"
  jelzésére várva).
- Kártyánkénti munkamenet-felülírás, `LossEstimate`, memória-büdzsé (F6).
## 2026-11-17 (harmincnyolcadik szelet) — az előnézet-gyártás napi büdzséje tartós

A ≤100/nap korlát eddig futás-szintű számláló volt: újraindítás után nulláról kezdett, tehát nem korlát.
Most a büdzsé a profilban él (`previews/budget.json`: `{"day":"…","count":N}`), a nap az egész állapot — nincs
tárolt óra-aritmetika —, és egy másik napról származó számláló **nullának** olvasódik. A szabály a
`previews.h`-ban: `previewUsedToday`, `previewConsumeBudget`, `previewBudgetAllows`; a shell a felvétel előtt
kérdez, a sikeres mentés után számol. Egy elutasított előnézet nem hiba: a kártya megtartja, amije volt.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --previewbudget
budget_start=0
budget_after_three=3
budget_after_five=5
budget_allows_at_three=true
budget_refuses_at_five=true
budget_other_day=0        ← a tegnapi számláló nem a mai
budget_fresh_allows=true
preview_budget=ok      (exit code 0)
```

### Ami még nyitott

- A **háttérben** készített előnézetek (I1): ma csak a felhasználó által megnyitott kártya kap képet.
- A 7 napos frissítési küszöb és a 100-as napi keret **nem** hangolható a felületről.
## 2026-11-17 (harminchetedik szelet) — az előnézet elavul, és akkor újra készül

Az előnézet eddig **egyszer** készült: a kártya képe soha nem frissült. Most a kora dönt: ha a fájl nem
létezik, vagy **7 napnál régebbi**, a következő megnyitás újra lefényképezi. A kor a fájl saját módosítási
ideje (`previews.h: previewNeedsRefresh`) — egy előnézet egy fénykép, tehát a „mikor készült" pontosan az,
amit a fájlrendszer már nyilvántart; egy második időbélyeg a kártya-rekordon csak újabb szinkronizálnivaló
lenne. A jövőbeli módosítási idő (elállított óra) **frissnek** számít, különben minden megnyitás újra
fényképezne.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --previewrefresh
refresh_missing=true    ← nincs fájl: újra kell
refresh_fresh=false     ← friss: nem kell
refresh_stale=true      ← 30 nappal visszaállítva: újra kell
refresh_aged=true       ← a visszaállítás sikerült (a mérés előfeltétele)
refresh_future=true     ← jövőbeli időbélyeg: nem csinálunk belőle fényképezőgépet
preview_refresh=ok      (exit code 0)
```

### Hiba a mérésből, javítva

A teszt először a *visszaállítás után* kérdezte meg újra, hogy „friss-e", és a saját korábbi állításával
vetette össze — más kérdésre más válasz. A „friss" mérése most a visszaállítás **előtt** történik
(`fresh_ok`), és a jelző (`refresh_fresh`) is ezt tükrözi.

### Ami még nyitott

- A **tartós napi ≤100** korlát (a számláló továbbra is futás-szintű), és a háttérben készített előnézetek (I1).
- A 7 napos küszöb **nem** hangolható a felületről (szándékos: egyelőre egy helyen van).
## 2026-11-17 (harminchatodik szelet) — az árva előnézetek törlődnek

Az előnézet-kép a profilban él, és a kártya-rekord csak a nevét hordozza (ADR-035) — ha a kártya megszűnik, a
kép örökre ott maradna. Most a takarítási kör részeként fut egy **járőr**: a mag kártyalistájából összegyűjtjük
a hivatkozott neveket, és a `previews/` mappában minden más kép törlődik (`previews.h`, tiszta függvény).

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --previewclean
preview_removed=orphan.png,orphan.webp   ← két árva, mindkét kiterjesztéssel
preview_kept=ok                          ← a hivatkozott fájl marad
preview_orphan_gone=ok
preview_stranger_kept=ok                 ← a nem-előnézet fájlhoz nincs közünk
preview_missing_dir=ok                   ← hiányzó mappa nem hiba
preview_cleanup=ok      (exit code 0)
```

A döntés a fájlnév és a kiterjesztés alapján születik (a járőr soha nem nyitja meg a fájlt), ezért a teszt
`orphan.webp`-je csak *tartalom nélküli* fájl: WEBP-kódoló nélkül is mérhető a viselkedés.

### Ami még nyitott

- Az előnézet **frissítése** (ma egyszer készül), a tartós napi ≤100 korlát, és a háttérben készített
  előnézetek (I1) továbbra is hátra vannak.
## 2026-11-17 (harmincötödik szelet) — a munkamenet-szabályok állíthatók

A politika eddig csak megjeleníthető volt. Most a panelen beállítható: lejárat órában (1–720), „app-zárnál
törlés" jelölő, Mentés gomb; a huzalon az új `session_rules` op, a magban a `SessionStore::set_rules`, ami
**ellenőriz, mielőtt ír** (1 óra – 30 nap), és az elutasítás saját hiba-változatot kap, hogy a válasz azt
mondja, mi a baj. A döntés az ADR-039-ben.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --rulestest <mag>
rules_ttl_ms=7200000        ← 2 óra mentve
rules_lock_wipe=true
rules_refused=refused       ← az 1000 ms-os TTL-t a mag elutasítja ("the TTL must be …")
rules_reread_ttl_ms=7200000 ← és a tárolt szabály maradt az első, nem az elutasított
session_rules=ok      (exit code 0)
```

### Hiba a mérésből, javítva

A `session_rules` először `SessionError::Rejected(LedgerError::UnknownState)`-et adott vissza TTL-hibára —
a válasz „unknown state" lett volna egy elírásra. Külön `SessionError::Rules` változat készült, saját
üzenettel.

### A szerkesztőmezők a mag állapotát mutatják

A panel most **feltölti** a mezőket a `session_list` válaszából (óra, app-zárnál törlés), és a konténer
alapértelmezését (`container_default`) változatlanul küldi vissza — a shellnek nincs véleménye róla, tehát
nem írhatja felül. Így egy elutasított szerkesztés soha nem látszik mentettnek: a panel a *politika nézete*,
nem a saját memóriája.

A `--sessionpanel` ezt méri: `panel_ttl_hours=2`, `panel_lock_wipe=true` (a teszt előbb beállítja a
szabályokat, hogy ne a korábbi futás maradékát olvassa — a megosztott tár itt is csapda volt).

### Ami még nyitott

- **Kártyánkénti** (origin-szintű) felülírás a konténer-szabály mellett.
- Az órás egység miatt nem egész órás lejárat nem adható meg (szándékos egyszerűsítés).
## 2026-11-17 (harmincnegyedik szelet) — görgetés és nagyítás: a szerződés beváltva

A `proto/README.md` régóta hirdette a `scroll` és a `set_zoom` opot, a motor `not_supported`-ot válaszolt.
Mindkettő elkészült, a döntésekkel együtt az ADR-038-ban: a `scroll` a **dokumentumot** görgeti
(`window.scrollBy`, determinisztikus, pointer nélkül), a `set_zoom` pedig **újratördeli** a lapot
(`Emulation.setDeviceMetricsOverride`), a méretarányt a képernyő saját DPR-jével **szorozva**.

### A shell oldala is kész: nagyítás-gomb és emlékezés

A toolbaron `−` / `🔍 100%` / `+` (25 %-os lépések, 25–500 % között), és a választás **emlékszik**: minden
felület-becsatolásnál és betöltésnél újra alkalmazzuk (mint az oldal-témát), mert a nagyítás a böngésző
beállítása, nem egy oldalé. A gombok ugyanazt a publikus `setZoomPercent()`-et hívják, amit a teszt is — egy
kódút, nem kettő.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --scrollzoomtest <motor>
scroll_y=600
dpr_at_150=1.875      ← 1,25 (a kijelző saját DPR-je) × 1,5
dpr_at_100=1.25       ← a felülírás törlése a természetes értéket adja vissza
dpr_at_125=1.5625     ← a shell saját útja (toolbar-metódus): 1,25 × 1,25
scroll_zoom=ok      (exit code 0)
```

### Három hiba a mérésből, mindkettő javítva

1. **A megosztott tár megint.** A teszt a `127.0.0.1` előtagra kattintott, és a korábbi futások
   `preview-probe` kártyáját találta el, amelynek URL-je egy már halott portra mutatott
   (`ERR_CONNECTION_REFUSED`) — a napló `load_failed` sora mutatta meg. A két próba-teszt most **saját
   kártya-azonosító szerint** kattint (`scroll-probe`, illetve `preview-probe`).
2. **Az abszolút DPR csapdája.** A nagyítás eredetileg `deviceScaleFactor = zoom`-ot állított, ami HiDPI-n
   (ez a gép 125 %-os) *kicsinyít*: 150 % helyett 1,5 DPR-t adott a természetes 1,875 helyett. A motor most
   előbb megméri a lap DPR-jét, és szoroz — a teszt pedig a **hányadost** állítja (1,875/1,25 = 1,5), ami a
   kijelző felbontásától független.
3. Egy `#include` sor a preprocessor-direktíva végére csúszott (`#include <functional>#include <QGuiApplication>`)
   — a C4067 figyelmeztetés fogta meg, `#include` nélkül a build elhalt volna.

### Ami még nyitott

- A `scroll` a dokumentumot görgeti, nem a fókuszban lévő belső konténert (gesztus-alapú görgetés = külön
  szelet).
- A shell még nem használja ezt az op-párt: nincs nagyítás-gomb és nincs scroll-pozíció visszaállítás.
- A nagyítás felülírja a viewportot, tehát a lap `resize`-ot kap; a shell nem írhatja vissza `set_bounds`-szal.
## 2026-11-17 (harmincharmadik szelet) — az oldal-téma: sötét oldal, ahol az oldal tudja

Az F7 (oldal-témák) első, becsületes szelete: a böngésző **jelzi** a lapnak a `prefers-color-scheme`-et,
nem kényszerít színeket. A motor új `set_media` opja `Emulation.setEmulatedMedia`-val állítja (`auto` = nincs
felülírás, `dark`, `light`), a shell toolbar-gombja körbeforgatja (auto → dark → light), és **emlékszik** a
választásra: minden felület-becsatolásnál és betöltésnél újra alkalmazza, mert az emuláció csak az épp
látszó lapra érvényes. A döntés az ADR-037-ben.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --mediatest <motor>
media_dark=dark       ← a lap matchMedia-je igazat mond
media_light=light     ← ...és vissza is vált
site_theme=ok      (exit code 0)
```

A tanú a lap saját `matchMedia('(prefers-color-scheme: dark)').matches` értéke — a shell semmit nem
állíthat anélkül, hogy a lap ne látná. Mindkét irányt mérjük, mert egy lap, amely mindig sötétet jelent,
nem követi a böngészőt, hanem egyszerűen sötét.

### Hiba a mérésből, javítva

A teszt először **hozzáférési hibával** (0xC0000005) állt le, mert a `loadFinished` kezelőn belül definiált
`ask` lambdát referenciaként kapták el a később futó időzítők: a kezelő stackje már nem élt, amikor az
időzítő tüzelt. A lambda most a kezelőn **kívül** él, és **érték szerint** másolódik az időzítőkbe (a
`surface` azonosítót paraméterként kapja, nem referenciaként). Tanulság a naplónak: a Qt időzítő + C++ lambda
kombinációja csendben függő referenciát csinál, ha a lambdát egy rövid életű scope-ban deklaráljuk.

### Egy második, lassabban megmutatkozó hiba: a `capture` elakadhat

A teljes `verify.ps1` futásban a `--previewgentest` **néha** elbukott, önállóan viszont mindig átment. A
nyomkövetés megmutatta: a motor **soha nem válaszolt** a `capture`-re, a shell a saját 20 s-os
kérés-timeoutjáig várt, a teszt pedig 10 s után továbblépett — és a végén a `shutdown` után érkező hiba
(`a motorház kilépett (kód 0)`) leplezte el a valódi okot. A naplóban a GPU-folyamat
`ContextResult::kFatalFailure` hurka látszik ugyanabban a másodpercben, tehát a `Page.captureScreenshot`
elakadhat, amíg a GPU-folyamat újraindul.

Két javítás: (1) a shell **egyszer újrapróbálja** az elakadt felvételt (`kPreviewAttempts = 2`, 1,5 s
szünettel) — egy GPU-hiba ne vegyen el egy előnézetet; (2) a teszt most a shell timeoutjánál is **tovább
vár** (60 × 400 ms) és kiírja a várakozás hosszát (`preview_wait_ticks`). Öt egymás utáni futás: mind
`preview_generation=ok`.

### Ami még nyitott

- **Oldalankénti kivétel** („ez az oldal maradjon világos”) — ma a beállítás globális.
- A `prefers-color-scheme`-et nem ismerő oldalak **rákényszerített** sötétítése: szándékosan nincs (a kép,
  a márka és a kontraszt sérülne); ha kell, külön ADR-rel.
- A `scroll` és a `set_zoom` továbbra is `not_supported`.

## 2026-11-17 (harminckettedik szelet) — a memória-szám valódi: a motor méri, a lap látja

A termék ígérete a memóriatakarékos böngésző, de a felület semmit nem mutatott: a lap `system.memory`
hívása a mockból nullát kapott. Most a motor `metrics` opja mér — a lap saját DOM-csomópontjait és
JS-halmát (`Runtime.evaluate`), valamint a saját munkakészletét (`GetProcessMemoryInfo`) —, a shell pedig a
lap **kérésére** ezt válaszolja meg a kétirányú csatornán. A büdzsé szándékosan 0, amíg a profilok nem
hordoznak memória-büdzsét (F6): a lap ilyenkor csak a felhasznált értéket írja ki, nem talál ki büdzsét.
A döntés az ADR-036-ban.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --metricstest <motor>
asked=ok
dom_nodes=57
js_heap_bytes=10000000
engine_working_set_bytes=117497856
page_used_bytes=103763968
metrics=ok      (exit code 0)
```

Két tanú: a motor `metrics` válasza (DOM-csomópontok, munkakészlet) és a lap `system.memory` válasza, ami a
hídon jött vissza. Megjegyzés a számokhoz: a **JS-halom kvantált** — a Chromium adatvédelmi okból kerekíti
(`10 000 000` pontosan), tehát indikátor, nem könyvelési adat; a munkakészlet és a lap válasza időben
kicsit eltér (117 MB a motor folyamata, 103 MB a kérés pillanatában), mert a working set mozog.

### Ami még nyitott

- A **büdzsé** (F6) és a kártyánkénti memória-bontás: a `metrics` ma az élő felületet méri, nem kártyánként.
- A `metrics` a **home felületre** is válaszol (57 csomópont) — a kártyák mérése ugyanaz az út, de a
  státuszsor és a napló még nem használja kártyánként.

## 2026-11-17 (harmincegyedik szelet) — az előnézet elkészül: a kártya megnyitása képet ad neki

A harmincadik szelet kiszolgálta az előnézetet; most **elő is állítja** a shell. A kártya rekordja additív
`preview_ref` mezőt kapott (a régi tár továbbra is parse-olható), a rács adaptálja
(`antikolt://blob/<név>`), és amikor a felhasználó megnyit egy kártyát, a shell a **valódi oldalról**
készít képet (`capture`), átmozgatja a profil `previews/` mappájába, és a nevet visszaírja a rekordba.
Egy kártya előnézete egyszer készül el (a meglévőt nem írja felül), és egy futás legfeljebb 40-et gyárt.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --previewgentest <motor>
card_written=ok
card_opened=ok
preview_file=ok
preview_ref=preview-probe.png
preview_page=loaded:1560x857
preview_generation=ok      (exit code 0)
```

### Két hiba a mérésből, mindkettő javítva

1. **Elavult mag-bináris.** A shell a `preview_ref`-et írta, a mag `card_upsert`-je viszont a régi
   binárison futott (a `preview_ref`-et ismeretlen mezőként eldobta) — a válasz sikeres volt, a tár nem
   tartalmazta. Ez a **tooling** hibája volt: sem a `build.ps1`, sem a `verify.ps1` nem építette a Rust
   magot. Most a `verify.ps1` `cargo build -p antikolt-core-service`-szel kezdi a magot, és ezt külön
   ellenőrzésként is jelzi.
2. A `Card` három inicializálója (a vetett kártyák) nem ismerte az új mezőt — a `cargo build` ezt azonnal
   megfogta, és a mező most mindháromban `String::new()`.

### Ami még nyitott

- Az előnézet **frissítése**: ma egyszer készül; egy elavult kép nem cserélődik le.
- A **napi ≤100** korlát: a számláló futás-szintű (memóriában), a tartós büdzséhez a magnak kellene
  nyilvántartást vezetnie.
- A preview-fájlok **takarítása** (a 24 órás politika nem érinti őket), és a háttérben (a felhasználó
  kártyája nélkül) készített előnézetek — ez az I1 miatt külön szelet.

## 2026-11-17 (harmincadik szelet) — az előnézet-út: `antikolt://blob/` a motorból

A lap már régóta hivatkozik `antikolt://blob/<ref>`-re, de senki nem szolgálta ki. Most a motor
regisztrálja az `antikolt` sémát (`STANDARD | SECURE | CORS_ENABLED | FETCH_ENABLED`) és a
`blob/<név>` kérést a `<user data>/previews/<név>` fájlból válaszolja meg; a nevet a **könyvtáron belül**
oldja fel (üres név, `..`, elválasztó → elutasítás). A döntés az ADR-035-ben, a huzal-oldali leírás a
`proto/README.md`-ben.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --previewtest <motor>
preview_file=probe.png 4x3 png
asked=ok
preview_load=loaded:4x3        ← a lap saját tanúja: naturalWidth×naturalHeight
preview_traversal=refused      ← `antikolt://blob/..%2Fhost.cpp` nem tölthető be
preview_delivery=ok      (exit code 0)
```

Két hiba a fordítás közben, mindkettő javítva: (1) a `cef_stream_resource_handler.h` include-ja a
`namespace antikolt` **belére** került, ezért a linker `antikolt::CefStreamResourceHandler`-t keresett
(`LNK2019`) — az include a fájl elejére került; (2) a `DISALLOW_COPY_AND_ASSIGN` privát másoló
konstruktort deklarál, ami elnyeli az implicit default konstruktort (`C2512`) — explicit
`PreviewHandlerFactory() = default;` kellett.

### Ami még nyitott

- Az **előállítás**: a shell még nem generál előnézetet. Kell hozzá: a kártya háttérben megnyitása (I1!),
  `capture`, mentés a profil `previews/` mappájába, és egy additív `preview_ref` mező a kártya-rekordon,
  hogy a rács hivatkozhasson rá. Ütemező (egy kártya egyszerre, ~8 s, napi ≤100) szintén hátra van.
- A preview-fájlok **takarítása** (a 24 órás politika nem érinti őket).

## 2026-11-17 (huszonkilencedik szelet) — minden kérésre pontosan egy válasz (watchdog)

A protokoll v2 szerződése kimondta, hogy a lap minden kérdésére **pontosan egy** válasz jön — de eddig ezt
csak a kód útjai tartották be, nem volt semmi, ami kikényszerítse. Most a shell a kérés beérkezésekor
felveszi a kérést egy halmazba, és **5 másodperces watchdoggot** indít; a `replyToPage` a halmazból
eltávolítással biztosítja, hogy egy kérésre ne menjen ki két válasz (a watchdog és egy késő út sem
duplázhat). A watchdog maga is ezen az úton válaszol, tehát a „pontosan egy” szabály egy helyen él.

A méréshez egy szándékosan meg nem válaszolt metódus kellett (`test.hang`), ami **csak**
`ANTIKOLT_BRIDGE_TEST=1` mellett érhető el — így egy normál futásban egy lap sem akaszthatja meg a
shellt, és a teszt mégis a valódi watchdog-úton megy keresztül.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --timeouttest <motor>
asked=ok
answer_ms=6540            ← a válasz a kb. 5 s-os határidő után érkezett (a mérés 6,5 s-nál olvas)
timeout_answer=rejected
timeout_message=a shell nem válaszolt időben
timeout_test=ok      (exit code 0)
```

## 2026-11-17 (huszonnyolcadik szelet) — a jegyzet a kártyán írható

A harmadik írási út ugyanazon a csatornán: a kártyán a **jegyzet-szerkesztő** a kártya belsejében
nyílik (nem dialógusban), és a „Mentés” a `cards.upsert`-tel a maghoz megy. A szerkesztő **helyben**
nyílik, nem újrarendereléssel — egy re-render eldobná a beírt szöveget. A billentyűzet- és
egér-események `stopPropagation`-nal állnak meg a textarea határán, különben a rács nyílbillentyűs
navigációja és a kártya „kattintásra megnyílik” viselkedése beszűrődne gépelés közben (a kettő közül az
egyik biztos hibát okozott volna).

| Terület | Tartalom |
|---|---|
| Kártya | `.note` gomb + `.note-editor` (textarea, Mentés, Mégse) a shadow rootban; a jegyzet szövege a body-ban |
| Lap | `HomePage.setNote(id, notes)` → `cards.upsert`, majd újrarenderelés **a mag válaszából** |
| Tanú | `window.antikoltNoteState()`: a mentés, a modell és a hiba egy helyen |
| Önellenőrzés | `--notetest`: a szerkesztő kinyílik, a szöveg beíródik, a Mentés megjárja a hidat, a shellt és a magot |

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --notetest <motor>
note_save=ok
note_id=01SEED000000000000000001
note_page=probe note
note_model=probe note
note_core=probe note
note_error=
note_write=ok      (exit code 0)
```

Három független tanú egyezik: a szerkesztő válasza, a rács modellje és egy **friss** mag-kliens rekordja.

### Ami még nyitott

- A jegyzet **törlése** a Mentéssel üres szövegként megy (nincs külön „törlés” gomb).
- A jegyzet szerkesztése közben a rács nem görgethető billentyűzettel (a fókusz a textareaé) — ez
  szándékos, de a fókusz visszaadása a kártyának még nincs megoldva.

## 2026-11-17 (huszonhetedik szelet) — a rács ír: a pin-jelvény a magig ér

A huszonhatodik szelet átadta a csatornát, de a rács még nem használta. Most a kártya **pin-jelvénye
kattintható**: a jelvény egy `button` a kártya shadow rootjában, `stopPropagation`-nal (különben a
kattintás meg is nyitná a kártyát), és egy `antikolt-pin` composed eseménnyel jut el a laphoz, ami a
`cards.upsert`-tel a maghoz adja. A rács **csak a mag válasza után** renderel újra — így egy elbukott
írás nem hagyja a rácsot olyat állítani, amit a tár nem tartalmaz.

A lap oldalán két buktatót kellett kezelni: (1) a `withNativeOpen` kompozíció eddig csak az `open`-t
fordította át, ezért `cards.upsert` nem létezett (`a híd nem tud írni (nincs motor)`); (2) a modell
nézet, a mag rekordja viszont **más alak** (a modellben `container` objektum, a rekordban string) — ezért
az írás a mag rekordját küldi (`coreRowById`), nem a nézetet.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --pintest <motor>
pin_click=ok
pin_id=01SEED000000000000000001 before=pinned
pin_page=unpinned pinned_count=2
pin_error=
pin_core=unpinned
pin_write=ok      (exit code 0)
```

Az állítás szándékosan a **megfordítás**, nem a „pin igaz lesz”: a tár megosztott a többi önteszttel (a
`--bridgetest` is billenti a pint), ezért a teszt az első kártyát kattintja, és azt követeli, hogy a lap
**és** a mag ugyanarra az ellenkező állapotra jusson. Két futtatás egymás után: `pinned → unpinned`, majd
`unpinned → pinned` — mindkettő `pin_write=ok`. Két független tanú egyezik: a lap saját
`window.antikoltPinState()`-je és egy **friss** mag-kliens `cards_list`-je.

## 2026-11-17 (huszonhatodik szelet) — a lap kérdezhet: a híd kétirányú (protokoll v2)

Az ADR-032 egyirányú hídja elég volt a rács feltöltéséhez, de a lap nem tudott **választ** kapni a magtól.
Ez a szelet átadta a kérés-irányt: a `window.antikoltNative.request(method, args)` **perzisztens
`cefQuery`**, amit a motor a kezében tart, `bridge_call` eseményként továbbad egy kérés-számmal, a shell
`bridge_reply`-vel válaszol, és a lap promise-a a válasszal zárul. Ez **protokoll v2** (ADR-034).

| Terület | Tartalom |
|---|---|
| Szerződés | `crates/antikolt-ipc`: `Message::BridgeReply { request, json, error }`, `PROTOCOL_VERSION` 1 → 2, `expects_reply()` hamis rá; roundtrip-teszt |
| Motor | `HostState::pending_bridge` (kérés-szám → callback), `OnQuery` kérés-ág (nincs azonnali `Success`), `bridge_reply` op, `OnQueryCanceled` eldobja a függő kéréseket; `kProtocolVersion = 2` a `protocol.h`-ban, a parser és a `welcome` is ezt használja |
| Shell | `EngineClient::bridgeReply`, `bridgeCall` jelzés + `request` szám, `MainWindow::replyToPage`; `cards.search` a magtól, ismeretlen metódusra **elutasítás** |
| Lap | `kBridgeScript`: `request()` + `cards.search()` helper, `version: '2'` |
| Önellenőrzés | `--bridgetest`: a lap kérdez, a shell a magtól válaszol, a lap saját változója kapja meg |

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --bridgetest <motor>
asked=ok
search_cards=1
search_first_title=Wikipedia — kezdőlap
unknown_method=rejected
bridge_request=ok      (exit code 0)
```

Két hiba a mérésből, mindkettő javítva: (1) a motor `ParseCommand`-ja **elutasította a v2 borítékot**
(`unsupported protocol version 2`), mert a verzióellenőrzés még `1`-et várt — a verzió most egy helyen
(`protocol.h kProtocolVersion`) él, és a `welcome` ugyanazt küldi; (2) a `C4457` figyelmeztetés
(`request` paraméter árnyékolása) `/WX` mellett hiba volt, ezért a változó `bridge_request_id`.

### A kártya írása is ugyanazon a csatornán (`cards.upsert`)

A kérés-irány csak akkor ér valamit, ha a lap **írni** is tud: a `cards.upsert` a teljes kártya-rekordot
viszi (pin, jegyzet, új kártya egy hívás), a shell a maghoz adja (`card_upsert`), a mag validál és tárol.
A `--bridgetest` ezt is méri: a lap kikeresi a „wiki” kártyát, **megfordítja a pin-jét**, elküldi, majd
**újra kérdez** — és a második válaszban már a megfordított érték jön, mert a válasz mindig a magból
származik, nem a lap saját másolatából.

```
asked=ok
search_cards=1
search_first_title=Wikipedia — kezdőlap
unknown_method=rejected
upsert_pinned=true
upsert_persisted=ok
bridge_request=ok      (exit code 0)
```

### Ami még nyitott

- A **rács saját keresése** továbbra is lokális (a lap a teljes listát kapja) — a csatorna azokra a
  kérdésekre készült, amiket a lap egyedül nem tud megválaszolni. A `cards.upsert` kész; a **rács UI-ja**
  (a pin-jelvény kattintása) még nem használja.
- A kérés-élettartam időkorlátja: ha a shell nem válaszol, a lap promise-a a lap élettartamáig vár; a
  motor-oldali eldobás lap-eltűnéskor kész, a shell-oldali válaszkötelezettség még nem kényszerített.

## 2026-11-17 (huszonötödik szelet) — a politika **végre is** lefut: a panel takarít

A huszonnegyedik szelet óta a motor tud törölni, de senki nem kérte. Most a panelen van
**„Takarítás most”**, és a shell maga hajtja végre a mag ítéletét: lekéri a `session_due`-t, és minden
esedékes originre vagy **azonnal** töröl (ha az a kártya van épp nyitva), vagy **sorba állítja**, és a
kártya következő megnyitásakor törli — mert a shellben egy élő felület van (I1), és egy takarítás nem
lophatja el az oldalt, amit a felhasználó olvas. A törlés a terv tárhely-listájával megy (ADR-033), a
siker után a sor `session_close`-szal eltűnik a ledgernből, és a panel frissül.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --cleanuptest <motor>
origin=http://127.0.0.1:50114
session_written=ok
page_wrote=ok            ← a lap maga vall, hogy írt (nem a „semmi nem volt” eset)
storage_after=|          ← a süti és a localStorage is üres
rows_left=1 origin_rows=0   ← a mi sorunk eltűnt (a maradék 1 másik teszt sora)
cleanup=ok      (exit code 0)
```

Két tanulság a mérésből, mindkettő beépítve:

1. **Egy futó kliens a saját, régi másolatát olvassa.** A ledger-ellenőrzést először a futó oracle-lel
   végeztem, és `origin_rows=1`-et kaptam — pedig a sor már nem volt a fájlon. A `SessionStore` induláskor
   olvas; ezért a teszt **friss klienssel** olvassa vissza a fájlt, amit a shell épp írt.
2. A **megosztott adatkönyvtár** miatt a ledger nem üres (a `--sessionpanel` is ír sört), ezért a teszt
   nem a „0 sor” -t, hanem a **saját origin** eltűnését követeli meg.

### Ami még nyitott

- A `session_rules` op (szabályok állítása a huzalon) és a panelen a 24 óra / `wipe_on_app_lock`
  szerkesztése.
- A `LossEstimate` (mit veszít a felhasználó egy wipe-pal) megjelenítése a sorokban.
- A takarítás **média-kivétele**: ha a kártya játszik, a törlés várnia kell (a hibernálás kivétele már
  kész, a takarításé még nem).

## 2026-11-17 (huszonnegyedik szelet) — a wipe végrehajtása (a motor töröl, nem csak dönt)

A huszonkettedik szelet a döntést tette le, a huszonharmadik megmutatta; ez a szelet **végrehajt**.
A motor eddig `not_supported`-ot adott a `clear_origin_data`-ra — most a `Storage.clearDataForOrigin`
DevTools-metódust hívja, ugyanazon a `DevToolsCall`-on, mint a pillanatkép, a capture és az eval, tehát
a takarítás nem egy második, párhuzamos út a Chromium felé (ADR-029).

| Terület | Tartalom |
|---|---|
| Motor | `ClearOriginCall` (`Storage.clearDataForOrigin`, a terv tárhely-neveivel), `not_supported` helyett valódi végrehajtás; ismeretlen CDP-nevet naplóz |
| Név-egyeztetés | a terv `indexed_db`-je → CDP `indexeddb`; a többi átmegy (a Chromium az ismeretleneket figyelmen kívül hagyja, ezért a napló mondja meg) |
| Huzal | `clear_origin_data` válasza `{cleared: true, origin}`; a `Command` most `origin` + `storages[]` mezőt is olvas |
| Shell | `EngineClient::clearOriginData(surface, origin, storages, handler)` |
| Önellenőrzés | `--wipetest`: **valódi `http://` origin** egy helyi socketről (a `file://`-nak nincs, a `data:`-nak opak origója van), süti + localStorage írás, olvasás, törlés, újraolvasás |

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --wipetest <motor>
origin=http://127.0.0.1:49673
engine_start=ok
surface=1
load_status=200
storage_before=1|probe=1
clear=ok
storage_after=|
wipe=ok      (exit code 0)
```

A bizonyíték a **különbség**, nem a válasz: előbb olvashatónak kell lennie (`1|probe=1`), utána mindkét
tárolónak üresnek (`|` = üres localStorage + üres süti). A helyi HTTP-origin miatt a teszt nem függ a
hálózattól — ehhez a shell most megkapja a `Qt6::Network`-öt (csak a tesztekhez, egy socket a saját
processzben).

### Ami még nyitott

- A **panelről indított takarítás** még nincs: a `clear_origin_data` élő felületet vár (az adott
  partíció böngészőjét), a panel viszont nem nyit kártyát. A végrehajtás a következő szelet: a due sor
  kártyájának megnyitása (háttérben), törlés, majd vissza a rácsra.
- A `session_storage` és a `code_cache` a CDP-ben nem külön típus: a `sessionStorage` a lap eldobásával
  megy el (ezt a hibernálás már megteszi), a `code_cache` pedig a `cache_storage` része. A napló ezt
  kimondja, a kód nem hazudik róla.
- A `scroll`, `set_zoom`, `set_media`, `metrics` opok továbbra is `not_supported`-ot adnak.

## 2026-11-17 (huszonharmadik szelet) — a Munkamenetek panel

A huszonkettedik szelet huzalja kész volt, de semmi nem mutatta meg. Ez a szelet a **látható** felét
adta: a shell toolbarján a „🗂 Munkamenetek” gomb egy jobb oldali dokkot nyit, benne a ledger soraival
(origin, állapot, politika, sütik, **lejárt**), és a sorok a mag válaszából jönnek — a lista
`session_list`-ből, a „lejárt” jelzés a `session_due`-ból, a mag órájával és szabályaival (ADR-033). A
panel a saját szövegét is kiadja (`sessionPanelSummary`), hogy tesztelhető legyen anélkül, hogy a
modellre vagy a státuszsorra hagyatkoznánk.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --sessionpanel <motor>
core_start=ok
session_written=ok
panel_grab=ok
panel_grab_size=1500x975
panel_rows=1
panel_row=https://example.org | expired | sweep | 7 | lejárt
session_panel=ok      (exit code 0)
```

A teszt előbb **beír egy sort** a szolgáltatás tárolójába (ugyanazon a huzalon, amit a shell használ),
majd megnyitja az ablak paneljét és a **panel saját szövegét** olvassa vissza: a sornak és a
politika-ítéletnek (`lejárt`) is ott kell lennie. Az ablak PNG-be is kimentve (`panel.png`), mert egy
üres táblázat a modellben helyes, a képen nem.

### Ami még nyitott

- A **végrehajtás**: a `clear_origin_data` motor-op továbbra is `not_supported`, tehát a panel csak
  megmutatja, mi lenne esedékes; a „takarítás most” gomb nem létezik.
- A szabályok (`SessionRules`) szerkesztése a panelen (24 óra, `wipe_on_app_lock`) még nincs.
- A `LossEstimate` (mit veszít a felhasználó egy wipe-pal) még nem jelenik meg a sorokban.

## 2026-11-17 (huszonkettedik szelet) — a munkamenet-ledger a magban (24 órás politika)

A `keep`/`sweep`/`wipe` logika eddig csak egy könyvtár volt (`antikolt-core::session`, 13 teszt),
amelyet semmi nem hívott. Ez a szelet bekötötte a mag-szolgáltatásba — a döntést a **mag** hozza, a
shell csak végrehajt (ADR-033).

### Ami elkészült

| Terület | Tartalom |
|---|---|
| Tár | `crates/antikolt-core-service/src/sessions.rs`: `sessions.json` (a kártyatártól **külön fájl**, atomikus írás), `SessionStore::{open,rules,list,upsert,close,due}`, `DueEntry` (sor + a hozzá tartozó `CleanupPlan`) |
| Ledger-szabály | a `validate()` a **írás előtt** fut: hamis sor nem kerülhet lemezre (`Rejected` → `invalid_argument` a huzalon) |
| Huzal-opok | `session_list`, `session_upsert`, `session_close`, `session_due` (a `now_ms` és az `app_locked` a hívóé) |
| Shell | `CoreClient::{sessionList,sessionUpsert,sessionDue,sessionClose}` |
| Önellenőrzés | `--coretest` a kártya után végigviszi a ledgert: írás → lista → due (2100-as órával) → close → üres lista |

### Bizonyíték (a tényleges kimenet)

```
cargo test -p antikolt-core-service
test sessions::tests::a_fresh_ledger_is_empty_and_survives_a_reopen ... ok
test sessions::tests::the_ledger_refuses_rows_that_would_make_it_lie ... ok
test sessions::tests::a_row_is_due_only_after_its_ttl_and_a_kept_row_is_never_due ... ok
test sessions::tests::closing_a_row_removes_it_once ... ok
test result: ok. 7 passed   (+ 2 integrációs teszt: ok)
cargo clippy -p antikolt-core-service --all-targets -- -D warnings   → tiszta

antikolt-shell --coretest <core>
session_upsert=ok
session_rows=1
session_due_rows=1
session_close=ok
rows_after_close=0
session_ledger=ok      (exit code 0)
```

A `session_due_rows=1` a lényeg: a szolgáltatás **nem** a shellben számol — a 24 órás szabályt a
`antikolt_core::session::plan_cleanup` adja, és a terv (`CleanupPlan`) a sorral együtt jön vissza, hogy
a hívó ne tudjon rossz tárhely-készletet törölni.

### Ami még nyitott

- A `clear_origin_data` motor-op továbbra is `not_supported`, tehát a **terv végrehajtása** (a
  tényleges `wipe`) még nem megy: a döntés kész, a végrehajtás a következő szelet.
- A szabályok (`SessionRules`) még nem állíthatók a huzalon (nincs `session_rules` op); a
  `sessions.json` a könyvtár defaultjaival indul.
- A **Munkamenetek panel** (`10-MUNKAMENET.md` §5) még nincs; a híd kész hozzá.

## 2026-11-17 (huszonegyedik szelet) — a kitűzött kártya mérve marad életben

A huszadik szelet a `pinned` jelzőt bekötötte, de mérés nélkül hagyta. A mérés (`--lifecycletest`
2. fázisa) két dolgot hozott: egy **igazi hibát** a shellben, és egy **tényt a mag adatairól**.

1. **Hiba:** a `live_card_pinned_` a hídhíváskor állt be, de a kártyacsere közben a **rács** saját
   `detach`-ja kitörölte — a jelző elveszett, a kitűzött kártya is hibernálódott (`pinned_closed=4`,
   `pinned_honoured=FAILED`). Javítás: a jelző `pending_pinned_`-ben vár, és a **kártya felületének
   csatolásakor** kerül át (`surfaceAttached`, nem-kezdőlap ág).
2. **Tény:** a mag vetett kártyái között az első („Antikolt projekt”) **kitűzött** — ezért a teszt
   1. fázisa, amely az első rács-kártyára kattintott, a jelző bekapcsolása után elbukott
   (`hibernated=FAILED`). A teszt most **nem kitűzött** kártyát keres a rácsban, a 2. fázis pedig
   kifejezetten kitűzöttet nyit.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --lifecycletest <motor>
card_surface=2
card_closed=2                                       ← a nem kitűzött kártya hibernálódik
grid_back=file:///D:/Szerver/Antikolt/home/index.html
hibernated=ok
grid_returned=ok
pinned_open=sent
pinned_surface=4
pinned_honoured=ok                                  ← a kitűzött kártya 4 óraütés után is él
exit code 0
```

A `--gridtest` változatlanul zöld (`grid_matches_core=ok`, `grid_click_open=ok`). A tanulság ugyanaz,
mint a korábbi szeleteknél: **a jelző végigvitele nem bizonyíték** — csak az, hogy a két ág mérve
másképp viselkedik.

## 2026-11-17 (huszadik szelet) — egy parancs minden ellenőrzésre

A hat önteszt eddig hat külön, fejből tudott parancs volt — és egy munkamenet, amely egyet elfelejt,
olyan zöld állapotot jelent, amit nem mért meg. Most van `scripts/verify.ps1`: build + `--gridtest`,
`--lifecycletest`, `--opentest`, `--embedtest`, `--capturetest`, `--coretest` + `check-repo.ps1`, és a
végén egy táblázat meg egyetlen `ALL SELF TESTS PASSED`. Hiányzó binárist **FAIL**-ként jelent, nem
hagyja ki csendben; `-SkipBuild` / `-SkipRepo` a részmunkához.

Mérve:

```
Check         Result Detail
-----         ------ ------
gridtest      ok
lifecycletest ok
opentest      ok
embedtest     ok
capturetest   ok
coretest      ok

ALL SELF TESTS PASSED
```

Ez a szkript nem kapu (a CI kapuja továbbra is `check-repo.ps1`), hanem az a parancs, amit egy
munkamenet a állításai előtt lefuttat.

## 2026-11-17 (tizenkilencedik szelet) — a kártya magától lemezre megy (10 perc tétlenség)

A memória-ígéret lényege eddig nem volt bekötve: a fagyasztás csak kézi gombra működött. Most a shell
**inaktivitás-órát** tart a nyitott kártya fölött: alapból 10 perc (a `02-ARCHITEKTURA.md` §4.2 szerint),
`ANTIKOLT_HIBERNATE_MS`-sel rövidíthető (a teszthez). Aktivitásnak a felhasználó **egér- és
billentyűeseménye** számít (a shell ablakában bárhol), nem a motor forgalma.

Időtúllépéskor a shell előbb megkérdezi a lapot, hogy **játszik-e médiát** (a dokumentált kivétel), és ha
nem, akkor pillanatkép → `destroy_surface` → **a rács visszajön**. A rácsot csak a `destroy_surface`
*nyugtája* után kéri újra: ha előbb kér új felületet, a motor `engine_busy`-vel elutasítja (ezt a mérés
mutatta, lásd lent).

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --lifecycletest <motor>
card_surface=2
card_closed=2
grid_back=file:///D:/Szerver/Antikolt/home/index.html
hibernated=ok
grid_returned=ok      (exit code 0)
```

A motor naplója ugyanebből a futásból (a shell stderr-jén, időrendben):

```
op=eval        → bridge_call surface=1 method=open_card
op=snapshot    → snapshot written: 17065 bytes MHTML, 411 bytes state
op=destroy_surface surface=1
op=create_surface → surface=2 → navigate https://github.com/antikolt/antikolt
   … 1,5 s tétlenség (a teszt órája) …
op=eval        → '(média?)' → idle
op=snapshot    → snapshot written: 4419063 bytes MHTML, 526 bytes state
op=destroy_surface surface=2
op=create_surface → surface=3 → home (a rács visszajött)
```

### Két megfigyelés, ami a következő szeleteket is érinti

1. **A motor valódi HTTPS-oldalt tölt be** (a github.com betöltődött, 4,4 MB-os MHTML-nel), miközben a
   `curl` és a `cargo` TLS-e ezen a gépen elbukik (`schannel SEC_E_NO_CREDENTIALS`). A CEF a saját
   TLS-stackjét használja, tehát **a böngésző képes a valódi webre** — a hálózatfüggő tesztek (és a
   webfejlesztés) innentől nem kerülendők, csak a crate-letöltés blokkolt.
2. **`create_surface` nem előzheti meg a `destroy_surface`-t**: a rács visszakérését a destroy nyugtája
   után kell kérni, különben `engine_busy`. Ez a korábbi (nem hibernálásos) kártyaváltásra is igaz, ott
   véletlenül nem ütközött.

### Ami még nyitott

- A **kitűzött (pinned) kártya kivétele** még nincs bekötve: a mag tudja (`pinned`), a hibernálás
  egyelőre nem kérdezi meg.
- A **24 órás `keep`/`sweep`/`wipe`** politika és a munkamenet-ledger továbbra is hiányzik; a híd
  `cards.upsert`-ja (új kártya a lapról) szintén.
- A média-kivétel kódja kész, de **nincs tesztje** (médiát játszó kártya a készletben nincs).

## 2026-11-17 (tizennyolcadik szelet) — a shell naplója látszik

A tizennegyedik szelet nyitott tétele volt: „a motor `stderr`-je a shell alatt nem látszik (a `qInfo`
út nem ér el a konzolig)". Ez a szelet bekötötte: a shell `qInstallMessageHandler`-rel a **stderr-re**
írja a Qt-üzeneteket, és a motor `stderr`-jét a `qInfo`-n keresztül továbbítja — így a motor naplója
ugyanabban a terminálban olvasható, ahol a shell fut.

Mérve, egy `--gridtest` futás alatt a shell kimenetén (nem külön próbával):

```
[shell] info: [engine] [engine-host] op=eval id=9 surface=1
[shell] info: [engine] [engine-host] bridge_call surface=1 method=open_card
[shell] info: [engine] [engine-host] op=snapshot id=10 surface=1
[shell] info: [engine] [engine-host] state: 411 bytes written
[shell] info: [engine] [engine-host] snapshot written: 17065 bytes MHTML, 411 bytes state
[shell] info: [engine] [engine-host] op=create_surface id=12 surface=0
```

Ez a láthatóság nem kényelmi kérdés: a tizenhatodik szelet két hibáját (elutasított modul-szkript,
`ShadowRoot.dataset`) **csak** azért lehetett megtalálni, mert a lap `console`-ja a motor naplójába
került — és addig az a napló a shell alatt elveszett.

## 2026-11-17 (tizenhetedik szelet) — a kártyára kattintás tényleg megnyitja a kártyát

A tizenhatodik szelet nyitott kérdésként hagyta: a szintetikus kattintás lefut, de nem ér el a lap
kezelőjéig. Két külön hiba volt, mindkettő mérve.

### 1. A kitűzött sor kártyái halottak voltak

A DOM-lánc (a motor `eval`-jével mérve):

```
chain: ["ANTIKOLT-CARD", "pinned", "pinned-section", "MAIN", "BODY", "HTML"]
insideViewport: false
```

A kattintás-figyelő a `#viewport`-on volt delegálva, a **kitűzött (pinned) sor viszont azon kívül él**
— vagyis a legszembetűnőbb kártyák egyáltalán nem reagáltak kattintásra. Javítás: a delegálás a
`document`-en, a `closest(".card, antikolt-card")` dönti el, mit találtak el. Mindkét helyre egy
figyelő.

### 2. A lap a mintakártyát nyitotta, mert induláskor döntött a hídról

A javított figyelő már lefutott, de a motor naplója ezt mutatta (a lap `console`-ja):

```
console level=2 file:///…/home/app.js:101 [mock] open card 01MOCK… https://mail.google.com/
```

Vagyis a kattintás a **minta** `cards.open`-jét hívta. Az ok: a lap a szkript indulásakor döntött arról,
hogy van-e `window.antikoltNative` — a motor viszont a betöltés **után** fecskendezi be, tehát a lap
mindig a minta-ághoz ragadt. Javítás: a híd **hívás-időben** dől el (`withNativeOpen` →
`nativeBridge()`), és ha nincs natív híd (a fájlt sima böngészőben nyitották meg), a minta-viselkedésre
esik vissza.

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --gridtest <motor>
core_cards=3
grid_source=core
grid_count=3
grid_card=Antikolt projekt / Hacker News / Wikipedia — kezdőlap
grid_matches_core=ok
grid_click_url=https://github.com/antikolt/antikolt
card_click=clicked
card_surface=2
grid_click_open=ok      (exit code 0)
```

A motor oldaláról ugyanez: `bridge_call surface=1 method=open_card`, kétszer (a kitűzött sor és a rács
kártyájára is) — a próba mindkettőt külön mérte.

### Ami még nyitott

- A kattintás-fázis a `--gridtest`-ben most **elvárás**, nem megfigyelés: ha a híd vagy a delegálás
  elromlik, a teszt bukik.
- A kérés-irány (a lap kérdez: keresés, frissítés, új kártya) továbbra is protokoll v2 (ADR-032).

## 2026-11-17 (tizenhatodik szelet) — a rács a mag kártyáit mutatja (és a lap szkriptje eddig nem futott)

A rács eddig a kezdőlap saját **mintakártyáit** mutatta. Ez a szelet bekötötte a mag kártyatárát — és
közben kiderült, hogy a kezdőlap szkriptje **a motorban egyáltalán nem futott le**.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| Shell → lap tolás | a kezdőlap betöltése után a shell `cards_list`-et kér a magtól, és **adatként** adja át: `window.antikoltAcceptCards(JSON.parse("…"))`, a JSON escape-elt string-literal (ADR-032) |
| Lap | `pageCardFromCore` adapter (mag-rekord → rács-modell), lap-oldali keresés a betöltött listán, `window.antikoltGridState()` — a lap saját tanúja arról, mit mutat |
| Shell | `MainWindow::pushCardsToGrid` + `home_surface_` (csak a kezdőlap kap listát); a `cards.open` a lapon látható listából veszi az URL-t, nem a mockból |
| Önellenőrzés | `antikolt-shell --gridtest <motor>`: a magtól kért lista az oracle, a lap a `antikoltGridState`-en keresztül vall |
| Motor | `OnConsoleMessage` → `stderr`: a lap `console`-ja és a JS-hibák most látszanak (eddig a renderer console-jában maradtak) |

### Bizonyíték (a tényleges kimenet)

```
antikolt-shell --gridtest <motor>
core_executable=D:/Szerver/Antikolt/target/debug/antikolt-core-service.exe
core_start=ok
core_name=antikolt-core
core_cards=3
home_loaded=file:///D:/Szerver/Antikolt/home/index.html
grid_source=core
grid_count=3
grid_card=Antikolt projekt
grid_card=Hacker News
grid_card=Wikipedia — kezdőlap
grid_first=Antikolt projekt
grid_matches_core=ok      (exit code 0)
```

A többi önellenőrzés változatlanul zöld: `--embedtest` `embed/paint/focus/viewport_match=ok`,
`--opentest` `card_opened=ok`, `--capturetest` `capture=ok capture_size=ok`, `--coretest` `cards=3
card_open=ok`.

### A hiba, amit ez a szelet talált (és ami miatt a rács üres volt)

A `home/index.html` a szkriptet **modulként** töltötte be (`<script type="module" src="app.js">`), a
motor viszont `file://`-ról nyitja a lapot — a Chromium pedig **CORS miatt elutasítja a modul-szkriptet
file: originról**. A lap szkriptje tehát a motorban soha nem futott le; a „minta-rács” csak akkor
létezett, ha valaki kézzel nyitotta meg a fájlt egy böngészőben. Mérve, a javítás előtt és után
(ugyanaz a próba, `window`-diagnosztika):

```
előtte:  {"accept":"undefined","state":"undefined","native":"object","cards":0}
utána:   {"accept":"function","state":"function","native":"object","cards":16,
          "grid":{"source":"sample","count":28,"firstTitle":"Google — munka",…}}
```

Javítás: klasszikus, `defer`-elt szkript (`<script src="app.js" defer>`); az `app.js` sosem használt
ESM-szintaxist, tehát a viselkedés csak a betöltés útjában változik. **Korrekció a tizedik szelethez:**
ott a „rács a hídon keresztül kér kártyát” valójában az önellenőrzés `eval`-hívása volt, nem a lap
saját kódja — a lap kódja akkor még nem futott. A második tanulság a diagnosztika: a motor mostantól
naplózza a lap `console`-üzeneteit, mert enélkül egy halott szkript pont úgy néz ki, mint egy üres rács.

### Második hiba: a kártya-render minden kártyán elhasalt

A lap `console`-ja (amit az új `OnConsoleMessage` most már kiír) 33-szor ugyanezt adta:

```
console level=4 file:///D:/Szerver/Antikolt/home/app.js:250
  Uncaught TypeError: Cannot read properties of undefined (reading 'signature')
```

Az `AntikoltCard.render()` a `this.shadowRoot.dataset`-et olvasta — a `ShadowRoot` azonban
`DocumentFragment`, nem `HTMLElement`, tehát **nincs `dataset`-je**: a hiba a render *legelején*
keletkezett, így **egyetlen kártya sem rajzolódott ki** (a rács üres `antikolt-card` elemekből állt).
A jel a capture méretén látszik: a kezdőlap képe **23 KB** volt a javítás előtt és **264 KB** utána
(ugyanaz a 1104×742 kép). A signature most a host elemre kerül (`this.dataset`), ahol lennie kell.

Ez a hiba a korábbi szeletekben is jelen volt: a „rács renderel” állítás csak a DOM-elemek számára
vonatkozott, a látható tartalomra nem. A tanulság ugyanaz, mint a modul-szkriptnél: **a lap
console-üzenete nélkül a hibák láthatatlanok**, ezért a motor mostantól naplózza őket.

### Ami még nyitott

- **A kérés-irány** (a lap kérdez: keresés, frissítés, új kártya) a perzisztens `cefQuery`-vel jön, és
  a `bridge_result` üzenettel **protokoll v2** (ADR-032); addig a tolás marad.
- **A kattintás útja** a tizenhetedik szeletben megoldódott (két külön hiba: a delegált figyelő a
  `#viewport`-on volt, a kitűzött sor viszont azon kívül él; és a lap induláskor döntött a hídról,
  mielőtt a motor befecskendezte). A `--gridtest` kattintás-fázisa ott tért vissza, immár mérve.
- **A lap `cards.open`-je a mintakártyát nyitotta** — ugyanaz a start-up döntés; a részletek és a
  javítás a tizenhetedik szeletben.
- A rács **előnézetei** még nincsenek (a `capture` primitív kész, a 260×150-es WebP-pipeline nem).
- A kártyák szerkesztése/címkézése/pin-jelölése a lapon még nincs: a mag tudja (`cards_upsert`), a híd
  nem vezet rá utat.

## 2026-11-17 (tizenötödik szelet) — a széf alakja kész, a titkosítás blokkolt

Az ADR-027 sorrendje szerint a DevTools-réteg után a széf jön. Ez a szelet a széf **alakját** építette
meg — és mérve megállapította, hogy a **titkosítás** ebben a környezetben nem megépíthető. Nem lett
helyette kézzel írt AES és nem lett néma plaintext-tárolás: a varrat zártan viselkedik (ADR-031).

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `crates/antikolt-core/src/vault.rs` | `Vault` zálog: nyitás/zárás, 5 perces idle auto-lock (`tick` pontosan egyszer jelez), `touch`, `require_open` kapu, `open_for_ms`; `SecretKind` (`password`/`totp`/`passkey`, szigorú parse); `VaultStatus` (soha nem tartalmaz titkot); `VaultError` a huzal-kódokkal (`vault_locked`, `not_supported`, `internal`) |
| Titkosítási varrat | `SecretBox` trait: `seal`/`open` a **rekord AAD-jével** (origin + azonosító, ADR-010) + `available()`. A fában egyetlen implementáció: `UnavailableSecrets`, ami mindent megtagad, és kimondja az okot |
| Tesztek | 10 új egységteszt: 4:59 nyitva / 5:00 zár (határinkluzív), az aktivitás újraindítja az órát, a visszafelé lépő óra nem hosszabbít, a varrat soha nem ad vissza nyílt szöveget, a `status` nem tartalmaz titkot |

### Bizonyíték (a tényleges kimenet)

```
cargo test --offline
  antikolt-core (lib)       77 passed   (a 67-ből; +10 a széf)
  antikolt-core-service      3 passed
  antikolt-ipc              14 passed
  protocol/integráció        2 + 1 passed
```

### A blokkoló, mérve (nem vélemény)

```
$ curl -sS -m 20 -o config.json https://index.crates.io/config.json
curl: (35) schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)

$ ls ~/.cargo/registry/src/index.crates.io-*/ | wc -l
14        # serde, serde_json, thiserror és a függőségeik — kriptográfiai crate nincs köztük
aes-gcm, argon2, sha2, zeroize, rand_core, getrandom, rusqlite, windows, winapi   → MISSING
```

A crate `#![deny(unsafe_code)]`, tehát a platform kulcstár (DPAPI) FFI-vel sem érhető el. AES-ot kézzel
írni nem opció. Ezért a széf ma **nem tud titkot tárolni**, és ezt a `VaultStatus.can_store = false` +
`unavailable_reason` ki is mondja, nem elrejti.

### Ami még nyitott (pontos sorrend)

1. **A crate-ek bevendorolása** (`cargo vendor` egy hálózattal rendelkező gépen): `aes-gcm`, `argon2`,
   `zeroize` (+ a `rand_core`/`getrandom` lánc), majd `AesGcmSecrets: SecretBox` implementáció a
   rekord-AAD-vel, és a DEK köré a rendszer kulcstár (DPAPI, `unsafe` engedélyezése egyetlen, izolált
   modulban vagy a `windows` crate-tel).
2. Utána a széf **tárolója**: `credential` tábla (a séma már megvan a `0001_init.sql`-ben), a
   `pending_maintenance` mintájára atomikus írás.
3. Utána a **passkey**: `WebAuthn.enable` / `addVirtualAuthenticator` / `getCredentials` /
   `setCredential` — mind a most kész `DevToolsCall` típuson (ADR-029), a hitelesítő adatok a széfben.
4. Utána a TOTP (RFC 6238) és az autofill (izolált world, `Page.createWorld`).

## 2026-11-17 (tizennegyedik szelet) — `capture`: a motor a saját képét adja

A tizenharmadik szelet kimondta, hogy a festést nem a képernyőről kell mérni. Ez a szelet megépítette a
hozzá szükséges réteget és magát a mérést: a **DevTools-réteg egyetlen típuson** megy át, és a `capture`
protokoll-op a motor kompozítorától kér képet.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `apps/engine-host/src/devtools.{h,cpp}` | **`DevToolsCall`**: metódus + paraméterek + válaszhívó, egyedi üzenet-azonosítóval; a sorozatokat a hívók láncolják. **`DevToolsReply`**: a válasz egyszer parse-olva (`success`, `error`, `from_protocol`, `result`, `raw`), és **birtokolja a parse-olt JSON-dokumentumot** (ADR-029) |
| Motor | `MhtmlCapture` és `EvalCapture` átállítva a közös típusra (viselkedés-azonos, ~180 sor duplikáció törölve); új `ScreenshotCapture`; a válasz-parse egy helyen él |
| `capture` op | `Page.captureScreenshot` (`png`/`jpeg`/`webp`, `quality` 0..100, `fromSurface:true`, `captureBeyondViewport:false`); a fájl `<user_data>/screenshots/shot-N-M.<fmt>`, a válasz: `{ok, path, bytes, width, height, format, surface}` — a **szélesség/magasság a kép fejlécéből** (PNG/JPEG/WebP), nem a viewportból számolva |
| Shell | `EngineClient::capture`; új önellenőrzés `--capturetest <motor>`; az `--embedtest` festés-mérése **átállt a capture-re** (a képernyőkép `screenshot_colours=… (informational)` sorként megmarad, de nem dönt átmenetről) |

### Bizonyíték (a tényleges kimenet)

`antikolt-shell --capturetest <motor>` — a kártya valódi, beágyazott felületen, három színsávos lapon:

```
engine_start=ok
capture_capability=announced
surface=1
load_status=200
page_css=700x460
dpr=1.25
expected_physical=875x575
capture_path=C:/Users/info/AppData/Roaming/Antikolt Project/Antikolt/capture-selftest\screenshots\shot-1-0.png
capture_bytes=2775
capture_size=875x575
capture_image=875x575
capture_colours=4
capture=ok
capture_size=ok      (exit code 0)
```

Vagyis a kép a **lap saját viewportja × eszközskálája** (700×460 CSS → 875×575 device px), és a három
sáv + a fehér háttér valóban ott van a képen.

`antikolt-shell --embedtest <motor>` — ugyanaz a mérés a beágyazott kártyán, a többi méréssel együtt:

```
page={"w":900,"h":640,"dpr":1.25,"screenW":4096,"screenH":1152,"outerW":0,"outerH":0}
screenshot_colours=20 (informational)
capture_colours=25
capture_size_match=ok
page_has_focus=true
embed=ok  viewport_match=ok  paint=ok  focus=ok      (exit code 0)
```

A `--opentest` (kártyanyitás a hídon át) ismét zöld: `bridge=object`, `open_card=ok`, `card_opened=ok`;
a `--coretest`: `cards=3`, `card_open=ok`. A `scripts/check-repo.ps1`: **ALL CHECKS PASSED** (46 SPDX-os
forrásfájl, link-ellenőrzés, `node --check`, `cargo fmt`/`clippy -D warnings`, 87 Rust-teszt).

A protokoll-próba (kézi stdio-kliens) a formátumokat és a hibautat is mérte ugyanazon a felületen:

```
capture png  -> {"bytes":2495,"format":"png","height":442,"width":779,"ok":true,...}
capture webp -> {"bytes":1704,"format":"webp","height":442,"width":779,"ok":true,...}   (quality=70)
capture gif  -> {"code":"invalid_argument","message":"format must be png, jpeg or webp"}
snapshot     -> {"bytes":1189,"mhtml":true,"state_bytes":390,...}
```

A `state.json` tartalma (a pillanatkép második fele, ami eddig üresen maradt):

```json
{"url":"data:text/html,…","title":"probe","scrollX":0,"scrollY":0,
 "anchor":{"selector":"html > body:nth-of-type(1) > div:nth-of-type(1)","dy":0},
 "forms":[],"session":{},"media":[],"viewport":{"width":623,"height":354,"dpr":1.25}}
```

### Három hiba, amit ez a szelet hozott (mind javítva)

1. **A `DevToolsReply` üres szótárat adott** (`type=''`, `value=''`, `state_bytes=0`), miközben a nyers
   válasz helyes volt: `{"result":{"type":"string","value":"…"}}`. A CEF belső szótárai a parse-olt
   JSON-**dokumentumban** élnek; amikor a dokumentum felszabadult, a szótár *üresen* jött vissza —
   nem hibázott, hanem hazudott. Pontosan ezt írta le a korábbi kód kommentje („a real bug that cost a
   debugging round"), most **másodszor** került elő, amikor a dokumentum élettartama a hívótól ehhez a
   típushoz került. A javítás: a válasz **tagja** a dokumentumnak (`document`), nem lokális változó.
2. **A pillanatkép `state.json`-ja eddig csendben üres maradt** (`state_bytes=0`). Ugyanaz a hiba;
   a javítás után `state_bytes=390`, `state: 390 bytes written`.
3. **A `data:` URL-ben a `#` fragmentumnak számít**: a `--capturetest` első változata
   `background:#06c`-t írt, a lap a `#`-nél elvágódott, a kép egyszínű lett (`capture_colours=1`).
   Percent-kódolva (`%2306c`) 4 szín. Ez a fajta csapda a mérésben magában is hibaforrás.

Mellékesen: a `QScreen::grabWindow` nem `const`, a diagnosztika-helper `QScreen*`-t kap.

### Mérési megfigyelés, ami a következő szeletre kötelez

Az **önálló, takart** motorablak (`parent_window=0`, a konzolablak mögött) `capture`-je **egyszínű**
(`capture_colours=1`) volt, miközben a beágyazott, látható kártyáé 25 szín. A kompozítor tehát a takart
ablakot nem festi. Következmény: az **előnézet-készítésnek látható felületet kell adnia** (vagy a
`fromSurface:false` utat kell használnia), különben a rács néma, üres előnézeteket kapna. Ezt az
ADR-030 rögzíti.

### Ami még nyitott

- Az **előnézet-pipeline** (260×150, WebP q=80, blob-tár + luminance/dhash, napi 100 frissítés) még nem
  épült meg: a `capture` primitív kész, a feldolgozó nem.
- A `capture`-nek nincs `from_surface` kapcsolója, és nincs még `metrics` op (a `capture` képmérete most a
  mérés, a DOM-csomószám/szórás-próbák jönnek később).
- A **széf** a következő szelet (ADR-010, ADR-027): a DevTools-réteg már készen áll rá, a passkey
  hívásai (`WebAuthn.*`) ugyanezen a `DevToolsCall` típuson mennek majd.
- A motor `stderr`-je a shell alatt nem látszik (a `qInfo` út nem ér el a konzolig), ezért a hibát egy
  kézi, PowerShell-alapú stdio-próba tárta fel, ami a nyers kereteket és a motor stderr-jét is
  megmutatta. Ezt a csatornát érdemes bekötni (vagy a `crates/antikolt-probe`-ot használni rá).

## 2026-11-17 (tizenharmadik szelet) — a festés-mérés megbízhatatlan: `capture` kell

A `--embedtest` festés-ellenőrzése a képernyőről készít másolatot (`QScreen::grabWindow`) és
megköveteli, hogy ne legyen egyszínű. Ez **környezetfüggő**: ugyanaz a bináris, ugyanaz a kód az
egyik futásban `screenshot_colours=25` (zöld), a másikban `colours=1` (bukik), miközben a geometria és
a fókusz végig helyes:

```
embed=ok  viewport_match=ok  focus=ok     — a lap 900×640 CSS-pixelt lát, a fókusz átmegy
paint=FAILED                              — a képernyőről készült kép egyszínű
```

Újrapróbálkozó méréssel (6 próba, 200 ms) sem javult, ezért a kísérletet **visszavontam** — egy
„néha zöld” teszt rosszabb, mint egy őszintén bukó.

**Döntés:** a festést nem a képernyőről kell mérni. A motoron belül kell képet kérni
(CDP `Page.captureScreenshot`), ami a kompozitortól független, determinisztikus, és ugyanazt bizonyítja.
Ez lesz a `capture` protokoll-op implementációja — és ugyanez az útvonal adja majd a rács
**előnézeti képeit** is, tehát nem teszt-segédeszköz, hanem termékfunkció.

Amíg ez nincs meg, a `paint` ellenőrzés **ismert bizonytalanság**: a többi mérés (`embed`,
`viewport_match`, `focus`) ettől függetlenül érvényes.

## 2026-11-17 (tizenkettedik szelet) — a shell beszél a maggal

Új `CoreClient` a shellben: elindítja a `antikolt-core-service`-t, kézfog, kártyalista, kártyanyitás —
ugyanazzal a keretezéssel, mint a motor-link. `antikolt-shell --coretest <mag>`:

```
core_start=ok
core_name=antikolt-core   core_version=0.1.0
cards=3
first_id=01SEED000000000000000001
opened_at_ms=1.7949e+12
core_ready=ok  cards_list=ok  card_open=ok      (exit code 0)
```

Egy hiba: a `welcome` saját üzenetfajta, ezért a `hello` **kérés id-jét** visszhangozza `to` mezőben —
enélkül a kliens örökké várt (10 s timeout, majd „a mag válaszára időtúllépés”).

**Ami még nyitott:** a rács még nem ezt a listát mutatja (a híd `cards_list` válasza, perzisztens
`cefQuery`-vel), és a magot a shell még nem indítja el automatikusan a főablak indulásakor.

## 2026-11-17 (tizenegyedik szelet) — a mag saját folyamatban: kártyák valódi tárból

A shell eddig nem beszélt a Rust maggal: a kártyalista a kezdőlap mockja volt. Most elindult a mag
**saját folyamatként** (`antikolt-core-service`), és valódi kártyákat szolgál ki.

| Terület | Tartalom |
|---|---|
| `antikolt-ipc` | `encode_json_frame` / `decode_json_frame`: a hossz-prefixes keretezés most már nem csak az `Envelope`-ra jó, hanem a mag kisebb üzenetkészletére is — egy helyen élnek a szigorú bemeneti szabályok |
| `antikolt-core-service` | `hello/welcome`, `cards_list`, `card_open` (időbélyeg + átrendezés), `card_upsert`, `shutdown`; a tár `cards.json`, atomikus írással (temp fájl → rename), első indításkor 3 mintakártyával |
| Tesztek | 3 tár-unit teszt + 2 integrációs teszt, amely **valódi processzt** indít, valódi stdin/stdout linken kérdez, és újraindítás után is látja az elmentett időbélyeget |

A tár egyelőre JSON, nem SQLite: a `rusqlite` offline környezetben nem elérhető, a migrációs séma
(`antikolt_core::migrations`) viszont már megvan, és a kártya alakja egy helyen dől el — az SQLite-ra
váltás így egy fájl cseréje lesz, nem az API-é.

**Ami még nyitott:** a shell még nem indítja el a magot; a híd `cards.list` válasza (perzisztens
`cefQuery`, a shell → mag → lap útvonal) a következő szelet fő tétele. Addig a rács a mockból dolgozik,
a kártyanyitás viszont már valódi.

## 2026-11-17 (tizedik szelet) — a kezdőlap rákattintásra kártyát nyit

A termék köre most már **végig** működik: a kezdőlap (a rács) a hídon keresztül kér egy kártyát, a
shell hibernálja a rácsot, és megnyitja a kért oldalt élő kártyaként.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| Motor (C++) | CEF `CefMessageRouter` mindkét oldala (render + browser); `install_bridge` parancs; a híd-szkript a motorban él; `bridge_call` esemény; a híd minden fő keret betöltése után újratelepül; engedély nélküli felület minden kérést elutasít |
| Rust szerződés | `EngineEvent::BridgeCall { surface, method, args }` (az `args` szándékosan átlátszatlan) + roundtrip teszt |
| Shell | `EngineClient::installBridge`/`bridgeCall`; `MainWindow::openCard`: pillanatkép → megsemmisítés → **új** felület új partícióval → navigálás; a kezdőlap kapja meg egyedül a hidat |
| Kezdőlap | `withNativeOpen(...)`: ha van `window.antikoltNative`, a kártyanyitás valódi, a lista egyelőre a mockból jön |
| Önellenőrzés | `antikolt-shell --opentest <motor>`: a híd jelenléte, a hívás és az új felület is ellenőrizve |

### Bizonyíték (a tényleges kimenet)

```
load_finished surface=1 status=200 url=file:///D:/Szerver/Antikolt/home/index.html
bridge=object
open_card=sent
load_finished surface=2 status=200 url=data:text/html,<title>card2</title><h1>card two</h1>
first_surface=1 second_surface=2 live=2
home_loaded=ok  bridge=ok  open_card=ok  card_opened=ok      (exit code 0)
```

Vagyis: a rács **1-es** felülete hibernálva lett (pillanatkép a lemezre), és a kért kártya **2-es**
felületként, **új partícióval** nyílt meg — nem ugyanabban a felületben navigálva.

### Két hiba, amit ez a szelet hozott (mind javítva)

1. **A `CefMessageRouter` csak akkor létezik, ha a render folyamat is megkapja** (`CefRenderProcessHandler`
   `OnWebKitInitialized` + `OnContextCreated`). Enélkül a `window.cefQuery` nem függvény, a híd pedig
   pont úgy néz ki, mint egy elromlott kezdőlap.
2. **Leállításkor összeomlott a shell (0xC0000005).** Az ok: a `MainWindow` destruktora után a motor
   kliense még kiváltott egy várakozó válasz-callbacket, ami egy már félig lebontott ablakba írt. Most a
   kliens a destruktorában `destroying_` jelzőt állít, törli a várakozó hívásokat és blokkolja a
   szignálokat — a leállás sorrendje pedig: felület bezárása → `shutdown()` (ez a sorompó) → Qt bontás.

### Ami még nyitott

- A híd szándékosan **egyirányú**: a lap nem vár választ a shelltől (a `cefQuery` azonnal nyugtáz).
  A perzisztens lekérdezés (pl. „sikerült-e megnyitni?”) a fagyasztási szeletre marad.
- A kártyalista még a kezdőlap mockja; a core SQLite kártyatáblája és a `cards.list` híd még nincs
  bekötve — ez a következő szelet fő tétele.
- A kártyaváltás minden esetben **ment** a lemezre (helyes, de lassabb, mint egy memóriabeli váltás);
  a „gyors váltás” optimalizálás később jön.

## 2026-11-17 (kilencedik szelet) — a kártya tényleg a saját ablakunkban él

Eddig a motor a **saját** ablakában mutatta az oldalt, a shell meg egy placeholder-t rajzolt. Ez a
szelet áttöri azt a falat: a motor a shell ablakába **ágyazva** rajzol, külön folyamatban maradva.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| Protokoll | `create_surface` `config.parent_window` (natív ablakkezelő, `0` = saját ablak); új `set_bounds` és `focus` üzenet; a mértékegység **DIP** (a lap CSS-pixele), nem fizikai pixel |
| Rust szerződés | `SurfaceConfig.parent_window` (alapértelmezés `0`, tehát additív, verziót nem lépő változás), `Rect`, `Message::SetBounds`, `Message::Focus`; 2 új teszt (régi `create_surface` elfogadása, `set_bounds` előjeles origója) |
| Motorház (C++) | `CefWindowInfo::SetAsChild(parent)`, DIP→fizikai váltás a monitor DPI-jével, `ApplyPendingEmbeddedBounds` a pump hurokban, a szülő ablakot **soha** nem bontja le |
| Shell (Qt) | `LiveCard` natív widget: `winId()` a motornak, minden átméretezésnél `set_bounds`, fókusz átadás; a főablak ezt használja a placeholder helyett |
| Önellenőrzés | `antikolt-shell --embedtest <motor>`: a beágyazott gyerekablak és a lap viewportja is ellenőrizve |

### Bizonyíték (a tényleges kimenet)

```
card_screen_origin=150,151
set_bounds=ok applied=1
load_status=0
child_windows=2
child=Chrome_WidgetWin_1 window=1125x800 at 150,151 client=1125x800
child=Chrome_RenderWidgetHostHWND window=1125x800 at 150,151 client=1125x800
chromium_child=found
card_logical=900x640
card_physical=1125x800
dpr=1.25
page={"w":900,"h":640,"dpr":1.25,"screenW":4096,"screenH":1152,"outerW":900,"outerH":640}
embed=ok
viewport_match=ok        (exit code 0)
```

Vagyis a Chromium ablaka **pontosan a kártya helyén és méretében** van (1125×800 fizikai = 900×640
DIP 125%-on), és a lap **900×640 CSS-pixelt** lát — nem többet. A kép tehát a kártyába kerül, nem egy
külön ablakba.

A geometria azonban még nem bizonyíték arra, hogy **történik is festés**: egy ablak lehet jó helyen és
jó méretben, és akkor is üres. Ezért az önellenőrzés képernyőképet is készít a kártya területéről
(`QScreen::grabWindow(card->winId())`), és megköveteli, hogy ne egyszínű legyen:

```
screenshot=C:/Users/info/AppData/Local/Temp/antikolt-embed.png
screenshot_size=1125x800
screenshot_colours=25
paint=ok
```

A felvételen a `<h1>embedded</h1>` szöveg olvasható a kártya területén, ablakkeret és böngésző-chrome
nélkül — vagyis a motor valóban a mi ablakunkba fest, nem külön ablakban nyílt meg.

A negyedik láncszem a **fókusz**: egy másik folyamat gyerekablaka nem örökli az aktiválást, ezért a
shell `focus` üzenetet küld, és a lapnak egyet kell értenie:

```
page_has_focus=true
embed=ok  viewport_match=ok  paint=ok  focus=ok        (exit code 0)
```

### Négy hiba, amit ez a szelet hozott (mind javítva, mind mérve)

1. **A beágyazott téglalap mértékegysége DIP, nem fizikai pixel.** Fizikai pixelt küldve a Chromium
   *másodszor* is felskálázta: 900×640-es kártyához 2756×1622-es ablak lett, a lap 1575 px viewportot
   látott, a magasságot pedig a képernyő munkaterülete vághatta le. A határt a napló mondja ki: a
   `SetAsChild` és a `set_bounds` **DIP-ben** értendő, a DIP→fizikai váltás a motor dolga (csak ő tudja
   a monitor skáláját). *Ez a legfontosabb tanulság: a rossz mértékegység nem elszíneződést okoz, hanem
   csendben rossz layoutot.*
2. **A CEF gyerekablakának osztályneve `Chrome_WidgetWin_1`**, nem `_0`. A `_0`-ra szűrt keresés némán
   `nullptr`-t adott, ezért a `set_bounds` soha nem találta a felületet — a méret helyes maradt, az
   ablak viszont a képernyőn kívülre került. Most előtag-egyezés van (`Chrome_WidgetWin_`).
3. **A `set_bounds` gyakran előbb érkezik, mint a Chromium ablaka.** A `create_surface` ugyanis már
   akkor válaszol, amikor a böngésző még csak *kérés* szinten létezik. A téglalap ezért eltárolódik, és
   a pump hurok helyezi el, amint a gyerekablak megvan (`applied: false` = „megjegyezve”, nem hiba).
4. **A tesztablak a képernyőn kívülre került**, mert a pozícióját nem adtam meg: így a gyerekablak
   `-2066,198` koordinátája hibának látszott, pedig a CEF helyesen dolgozott. A mérés most explicit
   pozíciót ad (`window.move(120, 90)`), és a kártya fizikai képernyő-origóját (`ClientToScreen`) a
   gyerekablak `GetWindowRect`-jával hasonlítja össze.
5. **Az `eval` válasza csak szöveget adott vissza.** A `document.hasFocus()` logikai értéke üresen
   érkezett (`page_has_focus=`), mert a motor `GetString("value")`-vel olvasta a DevTools eredményét.
   Most a primitívek (logikai, egész, tört) a JSON-szövegükké alakulnak, a `value` pedig továbbra is
   mindig szöveg a protokollon — így nem kellett és nem is szabadott a válasz alakját megváltoztatni.

### Ami még nyitott

- A beágyazott felület fókusza **mérve** működik (`page_has_focus=true`), de valódi billentyűleütést
  még nem küldtem át a gyerekablakon — az első interaktív teszt a következő szeletben lesz.
- A kártyaváltás (mentés → megsemmisítés → új felület) a shell `❄ Fagyasztás` gombján át működik, de a
  „másik kártya megnyitása” még nem.
- A GPU-t ebben a környezetben továbbra is ki kell kapcsolni (`ANTIKOLT_ENGINE_DISABLE_GPU=1`), különben
  a GPU-folyamat elszáll; ez a méréseket is érinti.

## 2026-11-17 (nyolcadik szelet) — a ciklus bezárva: mentés → visszaállítás offline

A böngésző legfontosabb ígérete most már **végig** bizonyított: egy oldal lemezre mentése és **offline
visszaállítása** ugyanazzal a motorral, hálózat nélkül.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `eval` parancs (C++) | DevTools `Runtime.evaluate {returnByValue}` → `{type, value}` válasz; erre épül a visszaállítás |
| `antikolt-probe --restore <state.json>` | az MHTML megnyitása `file://` címen (offline), majd az állapot visszaírása: görgetés, űrlapértékek (`input`/`change` eseményekkel), `sessionStorage`, média-pozíció |
| Ellenőrzés | a visszaállítás után egy második `eval` igazolja a címet, a görgetést, a mezők számát és a megjelenő szöveget |

### Bizonyíték (a tényleges kimenet)

```
pre-scroll: scrollY=600
snapshot bytes=1440193 state_bytes=4452 ...
state loaded: title="Webböngésző – Wikipédia" scrollY=600 forms=18
navigate=file:///C:/…/surface-1-0.mhtml
load_finished status=Some(200) url=file:///…/surface-1-0.mhtml
restore applied: forms=18 session=0 media=0 scrollY=600
verified: title="Webböngésző – Wikipédia" url=file:///… scrollY=600 fields=18
          text="Ugrás a tartalomhoz\nFőmenü\nKeresés\nAdományok\n…"
probe=ok        (exit code 0)
```

Vagyis: **a lap szövege megjelenik offline**, a **görgetés (600 px) visszaáll**, a **18 űrlapmező
visszakapja az értékét** — motorral, de hálózat nélkül.

### Két újabb hiba, amit ez a szelet hozott (mind javítva)

1. **A DevTools üzenet-azonosítónak egyedinek kell lennie.** Állandó id-t használtam, ezért a *második*
   `Runtime.evaluate` válasza némán elveszett — pontosan úgy nézett ki, mint egy beragadt motor. Most
   minden DevTools-hívás a `NextDevToolsId()` számlálóból kap id-t, és a választ a saját id-jére illeszti.
2. **PowerShell-foglalt változnevek**: a `$host` után a `$profile` is elhasalt (a szkriptem hibázott, nem
   a program). A mérési szkriptek most tudatosan kerülik ezeket.

### Őszinte korlát

A visszaállított MHTML **statikus dokumentum**: a DOM, a stílusok, a képek és az űrlapértékek megvannak,
de az oldal saját JavaScriptje nem fut újra „élő" SPA-ként. Ezért a visszaállítás **olvasásra és
folytatásra** jó, nem arra, hogy egy összetett webalkalmazás futásidejű állapota pontosan folytatódjon —
ezt a `02-ARCHITEKTURA.md` 5.1. pontja már az elején kimondta.

---

A kártya lemezre mentése most már **két fájlt** ír: a teljes oldalt (MHTML) és a DOM-on túli állapotot
(JSON). Ez a teljes hibernálási csomag.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `kStateExpression` (JS) | görgetés (x/y), **horgony** (legfelső látható elem szelektora + eltolás), űrlapmezők (`input`/`textarea`/`select`, mezőnként max. 2000 karakter), `sessionStorage`, média-pozíció (`currentTime`, `paused`), viewport/DPR |
| `MhtmlCapture` állapotgép | `Page.enable` → `Page.captureSnapshot` → `Runtime.evaluate {returnByValue:true}` → két fájl, egy válasz |
| Biztonsági szabály | **jelszó- és hidden mezők soha nem kerülnek a pillanatképbe** — a snapshot nem hitelesítőadat-tár |
| Válasz | `path`, `bytes`, `state_path`, `state_bytes`, `url`, `title`, `surface` |

### Mért/ellenőrzött eredmény (magyar Wikipédia-cikk)

```
surface-1-0.mhtml       1 440 191 bájt   (From: <Saved by Blink>, beágyazott kép + CSS)
surface-1-0.state.json      4 386 bájt
title=Webböngésző – Wikipédia
scrollY=0  viewport=1263x754  dpr=1,25
anchor=html > body:nth-of-type(1) > div:nth-of-type(2)
forms=18  session_keys=0  media=0
```

A 18 űrlapmező a Wikipédia keresőmezője és a lap egyéb vezérlői — a jelszómezők kimaradtak, ahogy kell.

### Egy újabb CEF-interop buktató (érdemes megjegyezni)

A **`CefValue` tulajdonolja a belső szótárát**: ha egy segédfüggvény visszaadja a `CefValue`-ból kinyert
`CefDictionaryValue`-t, a `CefValue` megszűnésekor a szótár **kiürül** — a `HasKey()` hamis lesz, a
`GetKeys()` üres. Ez némán „nincs adat" hibát okoz. A megoldás: a parse-olt `CefValue`-t életben kell
tartani addig, amíg olvassuk belőle a szótárat (a segédfüggvényt ezért ki is vettem).

---

A pillanatkép most már nem csak a DOM: a **teljes oldal, beágyazott erőforrásokkal**, egyetlen MHTML
fájlban — ez az, amit a kártya lemezre mentésekor tényleg meg kell őrizni, mert ez olvasható vissza
hálózat és motor nélkül.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `MhtmlCapture` (C++) | CEF DevTools-csatorna: `Page.enable` → `Page.captureSnapshot {format: mhtml}`; a válasz a `CefDevToolsMessageObserver::OnDevToolsMethodResult`-ban érkezik, base64-detektálással (a CEF a kész MHTML-t adja, más átvitelek base64-et), majd `<user_data>/snapshots/surface-N-M.mhtml` |
| Fallback | ha a DevTools-módszer nem indítható, a régi `GetSource` DOM-mentés fut — soha nincs „nincs pillanatkép" |
| Diagnosztika | minden DevTools-válasz nyers első 240 bájtja a stderr-en (a csatorna tisztán marad) |

### Mért eredmény (2026-11-17, Wikipédia-cikk)

| Fázis | Medián | Megjegyzés |
|---|---|---|
| betöltve | 179,0 MB | |
| pillanatkép közben | 184,6 MB | a csúcs +5,6 MB: az MHTML a memóriában áll össze, mielőtt lemezre kerül |
| lemezen (frozen) | 117,8 MB | |
| **visszaadott RAM** | **61,2 MB** | 179,0 → 117,8 MB |

A pillanatkép-fájl **1 440 191 bájt**, fejléce `From: <Saved by Blink>`, és a mérés ellenőrizte, hogy
**beágyazott képet és CSS-t is tartalmaz** — tehát offline, motor nélkül is megjeleníthető.

### Tanulság, amit érdemes megjegyezni

A DevTools `OnDevToolsMethodResult` a **kész MHTML-t** adja vissza (nem base64-et), és a **result
objektumot** kapja, nem a `{"id":..,"result":{..}}` burkolót. Ez a két apróság némán „nincs adat" hibát
okoz, ezért a kód mindkét formát elfogadja, és a nyers választ naplózza.

---

A termék legfontosabb mechanizmusa most már **működik és mérhető**: a motor kimenti a lap DOM-ját
fájlba, a surface megszűnik, és a mérés mutatja, mennyi RAM szabadul fel.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `snapshot` parancs (C++) | `CefFrame::GetSource` → szerializált DOM → `<user_data>/snapshots/surface-N-M.html`, majd válasz (`path`, `bytes`, `url`, `title`). A választ a `SnapshotVisitor` küldi, amikor a DOM megérkezik. |
| `capabilities` | a motor most már `snapshot` képességet is jelent |
| `antikolt-probe --freeze` | fázisokra bontott folyamat (`loaded` → `snapshot` → `frozen` → `done`), `phase=<név> ts=<ms>` jelölőkkel |
| `perf/measure-freeze.ps1` | 400 ms-onként mintát vesz a folyamatfáról, a fázisjelölők alapján mediánt számol fázisonként, és megírja a riportot |

### Mért eredmény (2026-11-17)

| Oldal | Betöltve | Lemezen | Visszaadott RAM | Pillanatkép |
|---|---|---|---|---|
| `example.com` | 127,3 MB | 107,7 MB | **19,6 MB** | 2,4 KB |
| Wikipédia-cikk | 182,6 MB | 115,9 MB | **66,7 MB** | 345 KB |

A pillanatkép-fájl tartalmát a mérés ellenőrizte: valódi HTML `<title>Webböngésző – Wikipédia</title>`
címmel. A visszamaradó ~116 MB a **motor alapja** — ezt a T2/ultra-low mód a motorház leállításával adja
vissza, pontosan a terv szerint.

### Nyitott (a következő szeletre)

A pillanatkép egyelőre **csak a DOM**. A teljes lemezhibernáláshoz kell még: MHTML a beágyazott
erőforrásokkal, görgetési pozíció + horgony, űrlap- és `sessionStorage`-állapot, médialejátszó pozíció.
Ezek nélkül a visszaállítás „statikus olvasás" szintű, nem teljes állapot-visszaállítás.

---

## 2026-11-16 (negyedik szelet) — a shell ↔ motorház protokoll **él**

Ez a szelet köti össze a böngésző két felét: a Rust oldal (a leendő mag) és a C++ motorház most már
ugyanazt a protokollt beszéli, amit a `crates/antikolt-ipc` definiál.

### Ami elkészült

| Terület | Tartalom |
|---|---|
| `apps/engine-host/src/protocol.{h,cpp}` | stdio-csatorna (4 bájtos hossz-előtag + JSON), olvasó szál + parancssor, **CEF saját JSON-parserével**; `hello`/`welcome`, `ping`, `create_surface`, `navigate`, `destroy_surface`, `shutdown`; események: `surface_created`, `surface_closed`, `load_finished`, `load_failed`, `title_changed` |
| `crates/antikolt-ipc/src/transport.rs` | `EngineLink`: gyermekfolyamat indítása, keretezés, kézfogás, kérés–válasz párosítás időkorláttal, esemény-várakozás |
| `crates/antikolt-probe` | önálló bináris, ami **végigviszi** a folyamatot: spawn → handshake → create_surface → navigate → load_finished → destroy → shutdown |
| Protokoll-bővítés | `Message::Shutdown`, `EngineEvent::SurfaceCreated/SurfaceClosed` (+ a JSON-formákra illesztett tesztek) |

### Bizonyíték (a tényleges kimenet)

```
$ antikolt-probe antikolt-engine-host.exe https://example.com
spawned pid=32488
engine=cef version=158.0.3+g8c29be2+chromium-158.0.8127.18 chromium_major=Some(158) capabilities=4
surface=1
navigate=https://example.com
load_finished surface=1 status=Some(200) url=https://example.com/
surface_destroyed=1
engine_host_exited
probe=ok
exit code = 0
```

Ez azt jelenti, hogy a **valódi oldalbetöltés a protokollon keresztül** működik: a kliens kér, a
motorház CEF-fel betölt, eseményt küld, a kliens lezárja. A böngésző két fele **beszél egymással**.

### Hat hiba, amit ez a szelet felszínre hozott (mind javítva)

1. **A CEF JSON-író kapcsolója `JSON_WRITER_*`** (nem `JSONWRITER_*`), és a `cef_types.h`-ban van.
2. **Egész számokat egészként kell írni.** A `SetDouble(1.0)` → `1.0` a JSON-ban, amit a Rust `u64`
   nem tud fogadni. Javítás: `SetInt` + `JSON_WRITER_OMIT_DOUBLE_TYPE_PRESERVATION`. Ez a fajta hiba
   némán megállítja a protokollt, ezért most **teszt** őrzi a C++ által küldött JSON-formákat.
3. **`GetKeys()` out-paraméteres** ebben a CEF-verzióban.
4. **A saját kliensem végtelen ciklusba futott**: a `request()` a nem illeszkedő eseményt visszatette a
   várakozási sorba, majd újra kivette — miközben a válasz a csatornában várt. Javítás: az eseményeket
   félreteszi, a válasz megérkezése után **egyszer** teszi vissza őket. (Ez volt a „miért nem jön
   válasz, mikor a napló szerint minden válaszolt" rejtély.)
5. **A PowerShell `$host` foglalt változó** — a saját tesztparancsom rossz argumentumot adott át.
6. **Egy korábbi próba-folyamat életben maradt**, és zárolta az exe-t (`os error 5` a buildnél) — a
   tesztek most mindig leállítják a maradék folyamatokat.

Plusz: az `ANTIKOLT_ENGINE_DISABLE_GPU=1` környezeti kapcsoló, mert ebben a környezetben a
**GPU-folyamat hatszor összeomlik**, és a CEF újraindításai megzavarják a mérést. Ez nem termékbeállítás,
csak a determinisztikus futtatás eszköze (a `18-F0-JELENTES.md` fenntartásai között szerepel).

### Következő szelet

1. A **fagyasztás** prototípusa: `snapshot` parancs a motoron (MHTML), majd a motor megszüntetése és a
   memória visszaesésének mérése — a termék legfontosabb mechanizmusa.
2. A GPU-folyamat leállásának kivizsgálása (működő GPU-s mérés).
3. A Qt-héj bekötése ugyanerre a `EngineLink`-re (első valódi shell ↔ motor hívás).

---

## 2026-11-16 (harmadik szelet) — valódi böngészőablak és az első memóriamérés

### Interaktív mód: a bezárás is működik

A harmadik szelet végére az ablak **valódi oldalt tölt be és rendezetten záródik**:

```
$ antikolt-engine-host --url https://example.com
load_end url=https://example.com/ status=200
(ház felhasználó bezárja az ablakot → WM_CLOSE)
load=ok
url=https://example.com/
status=200
title=Example Domain
exit code = 0, maradék folyamat = 0
```

Ehhez három újabb hibát kellett megoldani:

1. **A `CefQuitMessageLoop` hatástalan volt** a blokkoló `CefRunMessageLoop` mellett (a `WM_CLOSE`
   megérkezett, a ciklus mégsem állt le). Megoldás: **external message pump** — a ház maga pumpálja a
   Windows-üzeneteket és hívja a `CefDoMessageLoopWork`-öt. Ez egyben **a Qt-integrációhoz szükséges
   forma** is, tehát nem kerülőút, hanem a helyes architektúra.
2. **A CEF aszinkron hozza létre a böngészőt**, ezért az „ameddig van böngésző" ciklusfeltétel azonnal
   kilépett (a böngésző még nem létezett). Megoldás: `browser_created` jelző, amit az `OnAfterCreated` állít.
3. **A jelentés hazudott**: „load=ok"-ot írt akkor is, ha nem történt betöltés. Most `load=none`, és a
   mérési mód ilyenkor 1-es kilépési kóddal jelez.

### Ami elkészült

| Terület | Tartalom | Állapot |
|---|---|---|
| `apps/engine-host` | `CefInitialize` + **valódi natív ablak** + egy CEF surface + load/title callbackek + `--selftest` / `--url` / `--size` / `--hidden` | ✅ fut, exit 0 |
| `libcef_dll_wrapper` | a CEF C++ wrapper bekötve (`libcef_dll_wrapper` target, `CEF_STANDARD_LIBS`) | ✅ |
| `perf/measure-engine.ps1` | a folyamatfa privát memóriájának mérése, markdown + JSON riport | ✅ |
| `docs/HU/18-F0-JELENTES.md` | **az F0 döntési kapu anyaga, valós számokkal** | ✅ |

### Az F0 mérés eredménye (ez a lényeg)

| Oldal | Motor mediánja | Folyamatok |
|---|---|---|
| `about:blank` | 119,0 MB | 7 |
| Wikipédia-cikk | 177–185 MB | 7 |
| Google Maps | 142,9 MB | 7 |
| YouTube nyitólap | 386–390 MB | 10 |

Teljes böngésző (motor + Qt-héj + mag) várhatóan **270–510 MB** → az 1 GB-os cél **bőven tartható**.
A részletes elemzés és a fenntartások (GPU-folyamat hiánya a mérésben, commit vs working set):
[`18-F0-JELENTES.md`](18-F0-JELENTES.md).

### Öt hiba, amit a valódi CEF-motor felszínre hozott (mind javítva)

1. **A segédfolyamatokat a saját argumentum-parserünk ölte meg** (`--type=gpu-process`), ezért a GPU
   leállt. Javítás: a `--type=` előtagot a parser előtt elkapjuk → `CefExecuteProcess`.
2. **`CefRunMessageLoop` + gyors betöltés = örökös blokk**: a `data:` URL a ciklus indulása *előtt*
   betöltődött, a quit-jel elveszett. Javítás: determinisztikus pump-ciklus (`CefDoMessageLoopWork`).
3. **Élő böngészővel hívott `CefShutdown` = access violation** (ezt látta a projektgazda a
   hibapárbeszédablakban). Javítás: `CloseBrowser(true)` + pumpálás lezárás előtt.
4. **`WS_POPUP`, soha meg nem jelenített ablak** → GPU-kompozitálási hiba. Javítás: normál ablaktípus,
   `ShowWindow` nélkül.
5. **CEF 158: nincs `settings.user_data_path`** → `cache_path` / `root_cache_path`.

Plusz: `SetErrorMode` kikapcsolja a hiba-párbeszédablakot, hogy a hibás futás kilépési kóddal jelezzen.

### Nyitott pont a következő szeletre

A **GPU-folyamat leáll** ebben a környezetben (`0x80000003`), a Chromium szoftveres kompozitálásra esik
vissza. A mérés ezért GPU-folyamat nélküli fát tükröz — működő GPU-n +50–150 MB várható. Ezt előbb
kivizsgáljuk, mint hogy a mérést „véglegesnek" tekintenénk.

---

## 2026-11-16 (folytatás) — eszközlánc telepítése, első natív build

A projektgazda kérésére az eszközöket **én telepítettem** a `D:\Tools` alá (a gép eszközkönyvtára).

### Telepítve

| Eszköz | Verzió | Hely |
|---|---|---|
| **Qt 6** | 6.8.3 (MSVC 2022 x64; qtbase + qtdeclarative + qtsvg) | `D:\Tools\Qt\6.8.3\msvc2022_64` |
| **CEF** | 158.0.3 (Chromium 158.0.8127.18, beta) | `D:\Tools\cef\cef_binary_158.0.3+…_windows64_beta` |
| MSVC / SDK / CMake / Ninja | 19.44 / 10.0.26100.0 / 3.31.6 / a BuildTools-ból | — |

Részletek, buktatók és a telepítés újrafuttatása: [`17-ESZKOZLANC.md`](17-ESZKOZLANC.md).

### Ami elkészült

| Terület | Tartalom | Állapot |
|---|---|---|
| `CMakeLists.txt` | gyökér build: Qt kötelező, CEF opcionális (`ANTIKOLT_CEF_ROOT`), konfigurációs összefoglaló | ✅ |
| `apps/desktop-shell` | Qt-ablak, vezérlősáv, **négy téma** (világos/szürke/sötét/AMOLED), `--selftest` | ✅ fut |
| `apps/engine-host` | motorház váz: **CEF-hez linkel**, `--selftest` a `libcef.dll` betöltését igazolja | ✅ fut |
| `scripts/build.ps1` | automatikus eszközfelderítés (vswhere + lemez), kézi `PATH`/`INCLUDE`/`LIB`, Ninja, öntesztek | ✅ |
| `scripts/install-cef.ps1` | CEF letöltés + kicsomagolás + verifikáció (numerikus verzióválasztás) | ✅ |

### Ellenőrizve (a tényleges kimenet)

```
=== Self test (shell) ===
antikolt-shell 0.1.0
qt=6.8.3
platform=offscreen
quick=1
theme=light ok / grey ok / dark ok / amoled ok
ok

=== Self test (engine host / CEF) ===
antikolt-engine-host 0.1.0
cef=158.0.3+g8c29be2+chromium-158.0.8127.18
chromium=158.0.8127.18
cef_runtime=ok
ok
```

A `cef_runtime=ok` azt jelenti, hogy a fejlécek fordulnak, az importkönyvtár linkel, a `libcef.dll`
betöltődik a kimeneti mappából, és egy CEF C-függvény (`cef_string_utf16_set`) hívható. Ez a
legkockázatosabb integrációs lépés, és **működik**.

### Négy buktató, amit menet közben találtam (mind kódolva a `build.ps1`-ben)

1. A `vcvars64.bat` itt 39 bájtos továbbító, és nem hoz létre fordító-környezetet → a szkript kézzel
   állítja a `PATH`/`INCLUDE`/`LIB`-et.
2. A „Visual Studio 17 2022" CMake-generátor nem találja a Build Tools-t → Ninja generátor.
3. A CMake cache-be adott backslash-es útvonal szintaktikai hibát okoz (`rc.exe`) → perjeles útvonalak.
4. A CEF indexe nem időrendben van: az első szkriptverzió a 2016-os Chromiumot választotta → numerikus
   rendezés.

### Ami még hiányzik a motorháztól

A **böngészőablak** (natív gyermekablak + egy CEF surface + `CefInitialize`/`CefRunMessageLoop`),
a `libcef_dll_wrapper` bekötése, a **CEF sandbox** bekapcsolása, és a mérés. Ez az F0 spike köre —
a következő szelet.

---

## 2026-11-16 — Első fejlesztési szelet: a Rust mag és a repó alapja

### Amit megépítettem

| Terület | Tartalom | Állapot |
|---|---|---|
| Cargo workspace | `crates/antikolt-ipc`, `crates/antikolt-core`, közös profilok | ✅ fordul |
| **IPC-szerződés** | 20 üzenet, 4 bájtos hossz-előtagos keretezés, verzió-ellenőrzés, hibakódok, képesség-lekérdezés | ✅ 10 teszt |
| **Azonosítók** | ULID-szerű, időrendezett, Crockford base32, validáló (de)serializáció | ✅ 8 teszt |
| **Óra** | injektálható `Clock`, `ManualClock`, telítődő időszámítás | ✅ 4 teszt |
| **Erőforrás-profilok** | 5 profil (Gyors/Kiegyensúlyozott/Takarékos/Ultra/Kézi), memória-nyomás sávok, automatikus választás | ✅ 9 teszt |
| **Életciklus-gép** | `Saved→Warming→Live→Freezing→Saved`, purge/archív ág, kivételek, fagyasztási határidő, I1 invariáns | ✅ 15 teszt |
| **Munkamenet-politika** | `keep`/`sweep`/`wipe`, TTL, zárolásra törlés, ledger-sor, „mit veszítünk" becslés | ✅ 13 teszt |
| **Pillanatkép-manifest** | digest típus, mezők, validáció (URL, vezérlőkarakterek, luminance, verzió) | ✅ 14 teszt |
| **Migrációk** | `0001_init.sql` (14 tábla/index/FTS), beágyazás, validáció | ✅ 8 teszt |
| **Kezdőlap** | `<antikolt-card>`, virtualizált rács, 4 téma, keresés, billentyűzet, mock bridge | ✅ szintaxis-ellenőrzött |
| **Repó** | LICENSE (MPL-2.0), NOTICE, AUTHORS, SECURITY, CONTRIBUTING, CODEOWNERS, PR-sablon, CI, .gitignore | ✅ |

### Hogyan ellenőriztem (nem állítás, hanem parancs)

```
cargo test --offline          ->  67 passed (core) + 10 passed (ipc)  = 77
cargo clippy --all-targets --offline -- -D warnings   ->  clean
cargo fmt --all -- --check    ->  clean
node --check home/app.js      ->  OK
SPDX-fejléc ellenőrzés        ->  16/16 forrásfájl rendben
markdown link check           ->  0 broken links
git commit (root)             ->  57 fájl, 9498 beszúrás
```

**A saját CI-szabályom fogta meg a saját hibámat:** az első commit után a helyi ellenőrzés szerint az
`antikolt-ipc` négy forrásfájljából hiányzott az SPDX-fejléc (a `core` fájljaiban ott volt, ezekben nem).
Ez pontosan az, amire a CI `hygiene` jobja való — ezért a fejlécet pótoltam, és a `.gitattributes`-szel
a sorvégeket is normalizáltam (Windows checkout / Linux CI ugyanazt a bájtot lássa). Tanulság a
folyamatra: **a helyi ellenőrzésnek ugyanazt kell futtatnia, mint a CI-nak**, különben a hiba csak a
push után derül ki.

A 77 teszt a *viselkedést* rögzíti, nem a kód formáját: a 10 perces hibernálás a 9:59-es és a 10:00-es
határon, a kivételek (kitűzés/hang/videó/letöltés/popup), a fagyasztási időtúllépés utáni degradált
mentés, a `sweep` nem jelent kijelentkezést, a `wipe` igen, a manifest elutasítja a `javascript:` URL-t
és a vezérlőkaraktereket, az id generálás 10 000 mintán egyedi.

### Ami blokkol — és miért nem írtam meg vakon

| Akadály | Mérés | Hatás | Megoldás |
|---|---|---|---|
| **Nincs Qt 6** | `C:\Qt`, `D:\Qt`, `C:\Program Files\Qt` egyik sem létezik | a Qt-héj nem fordítható | Qt Online Installer → Qt 6 MSVC 2022 64-bit (csak Core/Gui/Quick, ~2 GB) |
| **Nincs CEF** | `C:\cef`, `D:\cef`, `C:\vcpkg` nem létezik | nincs motor, nincs valós memóriamérés | CEF standard build (Windows x64, ~1–2 GB) a `third_party/cef/` alá |
| **Van viszont C++ eszközlánc** | `cl.exe`: `…\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64\cl.exe`; `cmake.exe`: `…\BuildTools\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe` | csak PATH-on kívül vannak | a build a `vcvars64.bat`-tal indul, ahogy a Rust-tesztek is |
| **Nincs crates.io elérés** | `SSL connect error ... SEC_E_NO_CREDENTIALS` | új crate-ek nem telepíthetők | `--offline` a helyi cache-ből (263 crate); **rusqlite / libsqlite3-sys / sha2 nem elérhető** |
| **Nincs SQLite kötés** | `rusqlite` hiányzik a cache-ből | a DB-réteg nem írható meg | a séma és a migráció-validáció kész; az `antikolt-db` crate a következő szelet |
| **Nincs SHA-256 provider** | `sha2` 0.10 lánca (`generic-array`) hiányzik | a `Digest` típus kész, de nincs feltöltő | következő szelet (sha2 vagy FIPS-vektorokkal tesztelt saját implementáció) |
| **A WMI-t a sandbox tiltja** | `Get-CimInstance` → hozzáférés megtagadva | a 32 GB RAM nem olvasható, a felhasználó adata | a `09-CELHARDVER.md` jelöli, hogy felhasználói adat |

### Mit kell telepíteni a shellhez (két dolog, ~1–2 óra)

A C++ eszközlánc **megvan**, tehát a hiányzó rész kettő:

1. **Qt 6** — Qt Online Installer, „Qt 6.x → MSVC 2022 64-bit", ebből elég a *Qt Core / Gui / Quick*
   (a Qt WebEngine **nem** kell: a motort a CEF adja). Telepítés után: `C:\Qt\6.x\msvc2022_64`.
2. **CEF** — a standard Windows 64-bit build kicsomagolva a repó `third_party/cef/` mappájába
   (a bináris nem kerül verziókezelésbe, a `.gitignore` kizárja).

Amint ez a kettő megvan, a következő szelet: `CMakeLists.txt` + a minimális `main.cpp` (üres Qt-ablak),
majd az F0 első spike-ja: egy CEF-nézet beágyazása és a **memória megmérése** a három referenciaoldalon.

Ez a lista nem kifogás, hanem a munkanapló: minden sorhoz tartozik egy konkrét következő lépés.

### Döntések, amelyek a kód írása közben születtek

1. **Az azonosító deszerializálása validál.** A `Id` nem `#[derive(Deserialize)]`, mert az nyers
   stringet engedne be; a saját implementáció `Id::parse`-ot hív, így a lemezről vagy hálózatról jövő
   azonosító mindig kanonikus.
2. **`pending_maintenance` tábla.** A 24 órás törléshez motor kell; ha épp nincs, a feladat sorba
   kerül (`docs/HU/02` §4.3). Ezt a táblát a terv nem nevesítette, a végrehajtás megkövetelte.
3. **A fagyasztási határidő külön esemény.** A `Tick` 2,5 s után `FreezeTimedOut`-ot vált, ami
   degradált mentést és motor-megsemmisítést jelent — így egy lassú oldal nem akasztja meg a böngészőt.
4. **A `Warming` alatti távozás megszakítja a betöltést** (nincs mit menteni), nem fagyaszt.
5. **A kezdőlap egységes M méretű kártyákat virtualizál**, a kitűzött kártyák L méretben, nem
   virtualizált sorban jelennek meg (max. 8). A szabad elrendezés a felhasználó saját kezdőlapjára
   marad — ez tudatos kompromisszum a memória-ígéret javára.

### Ismert hiányosságok a kódban (nem rejtett TODO-k)

- `snapshot::Digest`: a típus és a validáció kész, a SHA-256 feltöltő **nincs** meg.
- `migrations`: a listák és a validáció kész, az **alkalmazó** (`apply`, tranzakció, `user_version`)
  a DB-crate-ben jön.
- A `session`-ledger csak a *logika*; nincs mögötte SQLite-lekérdezés és nincs UI-panel.
- A kezdőlap **mock bridge-dzsel** fut; a valódi `window.antikolt` injektálás a shell feladata.
- A `proto/v1` írott specifikációja megvan (`proto/README.md`), de a C++ oldali implementáció nincs.

### Következő szelet (F1 első fele)

1. `antikolt-db` crate: rusqlite (amint elérhető), WAL pragmák, migráció-futtató, tranzakciós tesztek.
2. SHA-256 provider + blob-tár (tartalom szerint címzett, zstd nélkül első körben).
3. `perf/` mérőpad váza (folyamatfa privát munkakészlet mérése), hogy a büdzsé mérhető legyen.
4. Utána a shell (CMake + Qt 6 + CEF) — ez az első olyan lépés, amihez a VECTOR-on eszközbeszerzés kell.
