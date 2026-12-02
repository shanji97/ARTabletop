# #121 — načrt pred premiki

Osnova: `f0db7a3f381934a64becbf52e364b2ece0a89319`, označena z lokalno
Git oznako `archive/eight-ball-before-121`. Oznaka varuje celotno sledeno
izhodišče Pythona in Unityja; lokalne/ignored različice niso vključene.

1. Popisati Python importe, Unity skripte, asmdef, scene/prefabe in njihove
   reference. Kandidata ne razglasimo za generičnega samo po imenu.
2. Ohraniti `Ball`, `BallType`, zbirke, uporabniške popravke, konfiguracijo,
   transport, kalibracijo, poravnavo in mešane module. Vmesnike za Harmonies
   oblikujemo skupaj pozneje. Format Python → Unity ostane enak.
3. Premakniti samo `CameraAnalysis/testing.py` v `python/testing.py` v tem
   arhivu. To je samostojen demonstrator za krogle in reprodukcijo #83;
   pregled Python AST in iskanje besedila nista našla njegovih uvoznikov.
   Izvorne bajte ohraniti. Dodati ekspliciten nalagalnik, ki ohrani stare
   importe in delovno mapo; nalaganje samo ne sme odpirati povezave.
4. Unity kode ali sredstev v tem zagonu ne premikati: z nameščenim CLI
   ni povezave do Editorja tega projekta in paket Pipeline ni odvisnost
   projekta. Brez dodajanja paketov ni opravljeno zahtevano preverjanje
   Editor compilation. Celoten Unity ostane obnovljiv na arhivski oznaki.
5. Zabeležiti kritične napake ločeno od premikov. Ozko odpravo nezaprtega
   socketa ob neuspelem connect preveriti z regresijskim testom. Predloge
   sprememb semantike praznega stanja ali C# integracije prepustiti pregledu.
6. Preveriti obnovo kode in projektnih nastavitev z `git archive` v pomnilnik,
   primerjati vsak obnovljen Git blob ter preveriti arhiviran demonstrator,
   ohranitev aktivne kode in Unity GUID/reference baseline. Ponoviti Python
   teste in compile/import preverjanja. Ne izvajati kamere, treninga ali GPU.

Rezultat je namenoma delni cleanup: varen arhiv, en izoliran premik in
popis ohranjene osnove. Celoten umik aktivnega biljardnega izvajanja ostaja
odprt, dokler ne preverimo Unityja in skupaj določimo meje skupnega modela.
