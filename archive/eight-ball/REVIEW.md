# #121 — nočni pregled 1. 12. 2026

## Rezultat

Pripravljen je obnovljiv Git arhiv Python in Unity izhodišča ter **delni cleanup**:
premaknjen je samo samostojen `testing.py`, dodani so nalagalnik, manifest,
popis odvisnosti, preverjanje obnove in regresijska testa arhivske poti.
Aktivni biljardni runtime in celoten Unity projekt ostajata ohranjena.
`Ball`, `BallType`, zbirke in uporabniški popravki niso odstranjeni ali preimenovani.

Osnova: `f0db7a3f381934a64becbf52e364b2ece0a89319`.
Arhivska oznaka: `archive/eight-ball-before-121`.
Popravek socketa: `e7834318bb8c647eaa2227c4d9d82036f4ece7aa`.
Končni HEAD pokaže `git rev-parse HEAD`; ta dokument je del naslednjega commita.
Pred združevanjem uporabi diff proti osnovi, ne proti stari veji `main`.

## Ponovljiva preverjanja

| Preverjanje | Rezultat in omejitev |
| --- | --- |
| `py -3.14 -B -m unittest discover -s PoolSimulatorComponents/CameraAnalysis/tests -v` | Baseline: 3/3 PASS. Novi test neuspelega connecta je najprej padel (0 klicev `close`), po popravku 4/4 PASS. Po arhiviranju 6/6 PASS. |
| `py -3.14 -m compileall -q PoolSimulatorComponents/CameraAnalysis archive/eight-ball` | PASS; compile ne dokazuje prisotnosti vseh izvajalnih odvisnosti. |
| `py -3.14 -B archive/eight-ball/audit.py --inventory` | AST uvozi, lexical C# reference, serialized lokalne GUID reference; 21 Python modulov, 71 C# skript, 8 asmdef, 7 scen, 19 prefabov. Ni podvojenih lokalnih GUID-ov v baseline. |
| `py -3.14 -B archive/eight-ball/audit.py` | PASS; dejanski tar stream iz `git archive` obnovi in preveri 221 izvornih/konfiguracijskih blobov; demonstrator se ujema z izvorom, Unity tree in formatter sta nespremenjena. |
| Prizadeti runtime importi in `demo.load_demo()` | PASS v obstoječem Python 3.14.8 okolju z NumPy 2.5.4; `connection`/`formatters` se uvozita, zgodovinski #83 builder vrne payload, socket factory je ob nalaganju nastavljena na napako in ni poklicana; cwd/sys.path sta obnovljena. |
| Dodatni import `calibration` / `stats_logger` | NI OPRAVLJEN v razpoložljivem okolju: manjka `pandas`. Modula nista spremenjena; paketov nismo nameščali. |
| `git diff --check` | Privzeto opozori na CR na spremenjenih vrsticah `connection.py`; izvorna datoteka je že v CRLF formatu. `git -c core.whitespace=cr-at-eol diff --check` in staged pregled sta PASS. CRLF in odsotnost končne nove vrstice sta ohranjena, Git nastavitve niso spremenjene. |
| Unity Editor compilation / Android / Quest | NI OPRAVLJENO. CLI 1.0.1, installed Editor 6000.3.26f1; `unity status --project-path <lastni projekt> --format json` tudi zunaj peskovnika vrne `STATUS_NO_INSTANCES`. Pipeline ni v manifestu; brez nameščanja/spreminjanja paketov ni dosegljive povezave. Unity premikov zato ni. |

Izvajalni Python za NumPy diagnostiko je obstoječi
`C:/Users/Aleksander/Desktop/ARPool_Magistrska/experiments/harmonies-feasibility/.venv314/Scripts/python.exe`.
Okolje je samo uporabljeno, ne kopirano ali spreminjano. Osnovni testi in arhivski
verifikator delujejo tudi s sistemskim Python 3.14 brez NumPy.

## Kritične ugotovitve

Spodnji rezultati so iz pregledanega **izoliranega .NET harness-a**, ki izlušči
obstoječe metode in uporablja minimalne nadomestke Unity okolja. Ne gre za
Editor compilation, Play Mode ali Quest test. Preverjeni predpogoj je veljaven
registriran Quest frame; kontrolni primer s skupaj podanimi pockets/balls uspe.

| Pomembnost / status | Sprožilec, dejansko vedenje in vir | Naslednji korak |
| --- | --- | --- |
| P1, reproducirano v izluščenih metodah | Dve vrstici istega veljavnega Python payloada (`p`, nato `b`) sprejemnik razdeli v dva zapisa. Pri zaporednih snapshotih izvorni frame postane neveljaven in prikazanih elementov je 0, kontrola s skupnim snapshotom pa prikaže 1. `UsbSocketReceiver.cs:233`, `TableService.cs:1268`, `:1288`. | Preveriti v lastnem Editorju in določiti ohranjanje geometrije/atomarnost posodobitve, brez spremembe wire formata. V tem delu ni C# popravka. |
| P1 kandidat / nedoločena semantika praznega stanja | `line_balls([])` vrne prazen niz. Neposredna uporaba prazne zbirke v `TableService` ohrani prej prikazani element (1); `ParseBlock` prazne vsebine ne posreduje (`UsbSocketReceiver.cs:486`). To je opažena omejitev; pričakovanje brisanja ni potrjen dogovor protokola. | Skupaj določiti razliko med »ni opazovanja« in »plošča je prazna«. Ne brisati žetonov ali časovno sklepanih slojev samodejno ob izgubi zaznave. |
| P2, reproducirano v izluščeni metodi | Vhod `\,\,so,0.9` parser sprejme kot en element pri (0,0), namesto da bi manjkajoč položaj ostal neznan/izločen. `UsbSocketReceiver.cs:722`, `:809`. | Potrditi pravila manjkajočih vrednosti in dodati dejanski parser test pred C# spremembo. |
| P2, reproducirano v izoliranem loopbacku | `StopServer()` ob odprtem odjemalcu vrne nadzor, bralna nit pa ostane živa do zaprtja odjemalca; preizkus svoj odjemalec nato zapre in nit pridruži. `UsbSocketReceiver.cs:111`. | Popravek življenjskega cikla preveriti v lastnem Editorju; ne ustavljati tujih procesov. |
| P2, popravljeno z regresijskim testom | Ob izjemi iz `connect()` je `_sock` prej ostal `None`, zato lokalni nov socket ni bil eksplicitno zaprt. Mock je dokazal 0 klicev close pred in 1 po posegu. To ni meritev dejanskega puščanja deskriptorjev; prej se je koda lahko zanašala na finalizacijo objekta. `connection.py:67`. | Socket je v lastništvu senderja že pred connectom; obstoječi exception cleanup ga zapre. Format, timeout nastavitve in javni API so ohranjeni. Commit `e783431`. |
| P2 sum, brez nove runtime reprodukcije | `Encoding.UTF8.GetString(buf, 0, read)` se izvaja za vsak TCP chunk posebej (`UsbSocketReceiver.cs:222`); split večbajtnega znaka je kandidat za napako. Tudi omejevanje vrste/taila, NaN/confidence, stale stanje različnih povezav, ročne korekcije po reconnectu in skladnost kalibracije še nimajo celotnega preverjanja. | Ločene ciljne reprodukcije in Unity preverjanje; ne označiti kot potrjeno ali odpravljeno. |

Wire fixture ter C# izhodi pred/po so enaki; spremenjen je le klic zapiranja
socketa. [Baseline](evidence/preflight-baseline.json) in
[po posegu](evidence/preflight-after.json) vsebujeta strojno berljive rezultate.
Izhodna koda harness-a je 1 zaradi preostalih neuspešnih preverjanj in je
pričakovana; ni predstavljena kot uspeh celotnega sistema.

Lokalna reprodukcija iz korena projekta:

```powershell
& 'C:/Users/Aleksander/Desktop/ARPool_Magistrska/experiments/harmonies-feasibility/.venv314/Scripts/python.exe' -B docs/reviews/issue-121-preflight/reproduce.py --output archive/eight-ball/evidence/preflight-after.json
```

Harness `docs/reviews/issue-121-preflight/reproduce.py` je predobstoječe nesledeno
lokalno delo, SHA-256 `018a19244e29da4762520fe31c2457189d8a4bf221c40b13d0c75550afd255b3`.
Pregledan in izveden je nespremenjen, **ni vključen v ta commit**. Za reprodukcijo
teh šestih diagnostik iz svežega klona je potreben še ta lokalni harness oziroma
pozneje odobren samostojen testni paket. .NET SDK 11.0.100 je bil že nameščen;
NuGet v preizkusu nima zunanjih virov. Uporablja samo začasno mapo in izoliran
loopback port, ne porta Quest 5005. Prvi sandbox poskus je bil zavrnjen pri socketu;
pregledani preizkus je bil ponovljen z dovoljenjem zunaj peskovnika.

## Preostali del #121

- Celoten aktivni biljardni Python/Unity runtime še ni umaknjen; Unity premikov ni.
- Pred ekstrakcijo skupnega jedra je potreben dogovor o domenskem modelu in
  preverjanje lastnega Unity projekta. Mešanih modulov ne brišemo, da ne izgubimo
  kalibracije, transformacij, transporta ali uporabniških popravkov.
- Statični pregled brez podvojenih lokalnih GUID-ov ne dokazuje pravilnosti vseh
  Inspector, package, Resources ali dinamičnih referenc.
- Zgornje odprte ugotovitve potrebujejo svoje ciljne teste in predloge nalog;
  večjih popravkov, novih vmesnikov in novega protokola ta cleanup ne vključuje.
- Uporabnik ročno pregleda in združi commita. Brez pull/merge/push in brez
  samodejnega zapiranja #121. Obnova in rollback sta opisana v [README](README.md).
