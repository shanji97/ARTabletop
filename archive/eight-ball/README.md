# Biljardni arhiv — #121

**Delni cleanup, za ročni pregled.** Biljardna Python in Unity implementacija
sta ohranjeni na natančno določenem Git izhodišču. Iz aktivne mape je umaknjen
samo samostojen demonstrator; celoten aktivni biljardni runtime še ni odstranjen.
Generični model in priklop Harmonies ostajata za skupni naslednji korak.

## Izhodišče in vsebina

- Osnova: `f0db7a3f381934a64becbf52e364b2ece0a89319` (`active-develop`, PR #120).
- Lokalna oznaka: `archive/eight-ball-before-121`, brez prepisovanja obstoječih oznak.
- Veja dela: `dev/ai/121-cleanup-archive-billiards`.
- [Načrt pred premiki](PLAN.md), [manifest premikov](manifest.json),
  [popis odvisnosti](inventory.csv) in [povzetek popisa](evidence/inventory-summary.json).

Popis obsega 21 Python modulov, 71 C# skript, 8 assembly definicij, 7 scen in
19 prefabov. V baseline ni podvojenih lokalnih GUID-ov. AST/tekstovni pregled
in pregled serialized GUID referenc nista dokaz popolne Unity integracije:
reflection, dinamični uvozi in reference paketov zahtevajo dodatno preverjanje.

`CameraAnalysis/testing.py` je brez spremembe vsebine premaknjen v
[`python/testing.py`](python/testing.py). Vsebuje sintetične biljardne podatke in
primer #83; statični pregled ni našel uvoznikov. Git blob in normalizirani SHA-256
sta zapisana v manifestu. Ostali Python moduli, celoten Unity projekt, `.meta`
datoteke, GUID-i, serialized fields in Inspector vezave ostajajo na izvornih poteh.

Ohranjeni so `Ball`, `BallType`, zbirke in uporabniški popravki. `TableService`,
`formatters.py`, sprejemnik in konfiguracija ostajajo mešani kandidati za poznejšo
ločitev. V tem delu ni uveden `IToken`, `LandscapeToken`, `TokenStack` ali nov protokol.

## Nalaganje demonstratorja

Iz korena repozitorija, brez kamere ali odpiranja socketa:

```powershell
py -3.14 archive/eight-ball/demo.py --list
```

Za uvoz dejanskega demonstratorja uporabi obstoječi Python 3.14 z NumPy, kot ga
zahteva `formatters.py`. Funkcija `load_demo()` v nalagalniku ohrani stare importe
ter ob vrnitvi obnovi delovno mapo in `sys.path`. Sama ne sproži pošiljanja.
Eksplicitni `--function synth_test` ali `--function issue_83_middle_lower_pocket_test`
zaženeta zgodovinski sender in ponavljata pošiljanje do prekinitve; to ni bilo
izvedeno v nočnem pregledu. Stari ročni klic poti `CameraAnalysis/testing.py`
nadomesti nalagalnik; izvornih klicateljev za ta skript ni bilo najdenih.

## Obnova

Oznaka pokriva **celotno sledeno izhodišče**, vključno s prvotno strukturo Python
in Unity, paketi, lockfile in projektnimi nastavitvami. Lokalna oznaka še ni
pushana. Za predajo arhiva jo mora uporabnik objaviti skupaj z vejo ali obdržati
preverjeni osnovni SHA v dosegljivi Git zgodovini.

```powershell
git rev-parse "archive/eight-ball-before-121^{commit}"
py -3.14 archive/eight-ball/audit.py
git archive --format=zip --output=billiards-before-121.zip archive/eight-ball-before-121
```

ZIP razširi v ločeno prazno mapo za pregled; ne čez umazan glavni checkout.
ZIP ni bil ustvarjen ali dodan v commit. Ponovljivi `audit.py` preveri dejanski
`git archive` v pomnilniku: 221 izvornih in konfiguracijskih datotek primerja z
njihovimi Git blobi. Ne razširja in ne kopira podatkov, uteži ali Unity Library.
Celotni binarni Assets niso vključeni v ta obnovitveni preizkus, ostajajo pa
ohranjeni na oznaki. Rezultat je v [restore-check.json](evidence/restore-check.json).

Po obnovi so potrebni zapisani Unity Editor **6000.3.26f1**, pripete odvisnosti
iz `Packages/manifest.json` in `packages-lock.json` ter ustrezno Python 3.14 okolje.
Relativne poti izvajanja ohrani glede na `CameraAnalysis`. Posebej pripravi lokalne
nastavitve in podatke. Oznaka ne vsebuje necommitanih lokalnih različic, ignored
datotek, okolij, Library, zunanjih modelskih uteži ali zasebnih nastavitev, ki niso
del osnovnega Git drevesa. Iz glavne mape ni bilo nič od tega kopirano.

## Preverjanja in odprto delo

Glej [poročilo](REVIEW.md) in dokazne JSON datoteke. Python compile preverjanje
in šest device-free testov so uspešni; dejanski import prizadetih modulov in
nalaganje arhiviranega demonstratorja sta preverjena z obstoječim okoljem
Python 3.14.8 / NumPy 2.5.4. Wire formatter in celoten Unity tree sta nespremenjena.

Unity CLI 1.0.1 je nameščen; preverjanje je našlo 1.1.0, brez nadgradnje.
`unity status --project-path <ta projekt>` tudi zunaj peskovnika ni našel Pipeline
povezave. Paket ni v manifestu in ni bil nameščen. **Editor compilation, Android
build, deployment in Quest vedenje niso preverjeni.** Zato v tem delu ni Unity
premikov. Dodatni import kalibracije/beleženja v razpoložljivem Python okolju
je blokiran z manjkajočim `pandas`; odvisnosti niso bile samodejno nameščene.

Za nadaljevanje: zagotoviti pregled lastnega Editorja, dogovoriti mejo skupnega
modela in šele nato varno umakniti odvisno biljardno izvajanje. Ne združuj tega
arhiva z navideznim zaključkom celotnega #121.

## Rollback

Popravek socketa je samostojen commit `e7834318bb8c647eaa2227c4d9d82036f4ece7aa`.
Arhivski premik in dokumentacija so naslednji ločen commit. Pred združevanjem
preglej `git log --oneline f0db7a3..HEAD` in diff. Uporabnik združuje ročno.
Ob običajno združenem AI commitu uporabi `git revert <commit>`; ne uporabljaj
`reset --hard` čez lokalno delo. Izvorni demonstrator je vedno obnovljiv po
oznaki/izvornem blobu iz manifesta. Lokalni spremembi glavnega `AGENTS.md` in
`ARCHITECTURE.md`, oba nesledena dokumenta ter sedem Git zastavic niso del tega commita.
