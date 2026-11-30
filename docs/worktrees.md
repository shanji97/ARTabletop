# Ločene delovne mape za agente

Worktree je dodatna mapa istega Git repozitorija. Vsaka ima svoje datoteke,
trenutni commit (HEAD) in indeks, kamor `git add` pripravi spremembe za commit.
Tako lahko CV in Quest delo potekata hkrati v različnih mapah.

- **Chat** hrani pogovor, navodila in povezave do delovnih map.
- **Subagent** je pomočnik za omejeno nalogo znotraj chata. Privzeto deli mapo
  z drugimi agenti; za izolacijo mu izrecno dodelimo drug worktree in obseg datotek.
- **Veja** je ime za zaporedje commitov, npr. `codex/harmonies-cv`.
- **Worktree** je dejanska delovna mapa, vezana na eno vejo. Iste veje ne
  uporabljamo hkrati v dveh worktreejih. Nova mapa sama ne zažene agenta ali chata.

## Pripravljeno 20. 11. 2026

Osnova **B** je lokalno preverjeni commit
`ab3c4b16766a0d4819a7973ae90d6f0d31b8f400`.
Poti so lokalne; OneDrive ostaja samo za backup.

| Namen | Absolutna pot | Veja | Izhodišče |
| --- | --- | --- | --- |
| Glavni checkout; uporabnikovo obstoječe delo | `C:/Users/Aleksander/Desktop/ARPool_Magistrska` | `spike/harmonies-feasibility` | HEAD B, z lokalnimi spremembami |
| Ta navodila, issue #119 | `C:/Users/Aleksander/.codex/worktrees/0590/ARPool_Magistrska` | `codex/worktree-workflow` | B; dodatni commit vsebuje samo ta dokument |
| Prihodnje Python/CV naloge | `C:/Users/Aleksander/.codex/worktrees/harmonies-cv/ARPool_Magistrska` | `codex/harmonies-cv` | B; ob pripravi čisto |
| Prihodnje Unity/Quest naloge | `C:/Users/Aleksander/.codex/worktrees/harmonies-quest/ARPool_Magistrska` | `codex/harmonies-quest` | B; ob pripravi čisto |
| Obstoječi Boxer rezultati; pripada drugemu chatu | `C:/Users/Aleksander/.codex/worktrees/boxer-harmonies-results/ARPool_Magistrska` | `codex/boxer-harmonies-results` | HEAD `0abb2879c2bc665792a00e579c870a50e6950969`, potomec B |

CV in Quest sta pripravljeni Git kopiji. Nameščenost Pythona, paketov, Unityja
in Android orodij ni bila preverjena. Raziskovalna implementacija ni bila začeta.
Dokument je za zdaj samo na veji `codex/worktree-workflow`.

Pri pripravi so preverjeni seznam petih worktreejev, ločene veje in indeksi,
čistost CV/Quest map (tudi brez ignored datotek in posebnih Git zastavic) ter
`git diff --check`. Izvorne lokalne spremembe so preverjene z zgoščenimi vrednostmi.

V glavnem checkoutu so ohranjeni lokalni `AGENTS.md`, `ARCHITECTURE.md`, dva
nesledena dokumenta in sedem zastavic `skip-worktree`. Nova worktreeja vsebujeta
verziji navodil iz B; pred novo nalogo preberi tudi trenutno lokalno verzijo
navodil v glavnem checkoutu. Ne prepisuj je in je ne dodajaj v svoj commit.
Boxerjeva mapa ostaja namenjena chatu »Harmonies · Boxer za 4–12 mm«.

## Kako naročiti delo

Za novo nalogo izberi pripravljeno mapo in agentu podaj konkreten cilj.
Primer predloge za CV (besedilo v kotnih oklepajih zamenjaj z dejansko nalogo):

> Delaj v `C:/Users/Aleksander/.codex/worktrees/harmonies-cv/ARPool_Magistrska`,
> na veji `codex/harmonies-cv`. Vsak ukaz naj izrecno uporabi to delovno mapo.
> Naloga: <konkreten CV cilj in merilo uspeha>. Spreminjaj samo
> `experiments/harmonies-feasibility/<naloga>/`, vključno z njenimi testi.
> Najprej preveri HEAD, status, ignored/untracked datoteke in `git ls-files -v`.
> Preberi veljavna projektna navodila, tudi lokalna navodila glavnega checkouta.
> Opravi osnovni pregled pred spremembami in ustrezna preverjanja po njih.
> Ob predaji navedi osnovni in končni SHA, diff, teste, omejitve in pot za rollback.
> Ne združuj ali potiskaj vej; združitev opravi uporabnik.

Za Quest uporabi njegovo pot in vejo. Pred nalogo določi konkretne dovoljene
datoteke znotraj `PoolSimulatorComponents/PTS_2/`; CV agent jih ne ureja.
Skupne sheme, testne podatke, konfiguracijo ali dokumentacijo dodeli enemu agentu.
Spremembe pogodbe med Python in Unity preveri na obeh straneh z istimi testnimi podatki.
Če potrebni testi manjkajo ali je sprememba negotova, upoštevaj izolacijo na
`dev/ai/<naloga>` iz [projektnega workflowa](project-workflow.md#review-and-rollback).

Obseg ostaja ena osebna Harmonies tabla, osnovni kopenski biomi in neprosojni
žetoni. Najprej primerjava single-frame in temporal rekonstrukcije, nato minimalen
registriran Quest overlay. Cilji: Python 3.14, Unity 6.3, Quest 3 Android/OpenXR.
Formalna odobritev teme ostaja nepreverjena.

## Kaj ostane skupno

Worktreeji imajo ločene indekse, delijo pa Git zgodovino, veje in praviloma
konfiguracijo repozitorija. Brisanje ali spreminjanje skupnih vej vpliva na vse.
Agenti naj ne spreminjajo tujih vej, zastavic ali skupnih nastavitev.

GPU, WSL, kamera, Quest, ADB in omrežna vrata so skupni viri. Pred uporabo se
dogovori za enega izvajalca; procesov drugega agenta ne ustavljaj. Vsak tek naj
piše v svojo mapo rezultatov. Skupni vhodni podatki naj bodo samo za branje.
Ne kopiraj samodejno `.venv`, Unity `Library`, uteži, velikih podatkov ali zasebnih
nastavitev. Izvajalna okolja pripravi ločeno, ko jih konkretna naloga potrebuje.

## Pregled, ročna združitev in arhiv

Ob predaji preveri `git worktree list`, vejo, `git status --short --branch`,
`git ls-files -v`, `git diff --check` ter diff in teste glede na zabeleženo osnovo.
Za ta dokument zadošča pregled dokumentacije; Python/Unity/GPU testi niso potrebni.
Trenutni commit posamezne mape dobiš z `git -C <absolutna-pot> rev-parse HEAD`.

Glavni checkout je trenutno umazan. Uporabnik naj najprej varno uredi svoje
lokalno delo, preveri tudi datoteke pod zastavicami in izbere ciljno vejo.
Nato pregleda spremembe, npr. iz mape za navodila:

```powershell
git -C C:/Users/Aleksander/.codex/worktrees/0590/ARPool_Magistrska diff ab3c4b16766a0d4819a7973ae90d6f0d31b8f400 codex/worktree-workflow -- docs/worktrees.md
```

Ko je cilj primeren za združitev, uporabnik ročno združi izbrano vejo ali prenese
izbrani commit s `cherry-pick`. Po vsaki veji ponovi prizadeta preverjanja;
CV in Quest vej ne združuj slepo skupaj. Nezdružen rezultat ostane dosegljiv po
veji in SHA; za razveljavitev običajno združenega AI commita uporabi `git revert`.

Ko mapa ni več potrebna, Codexu naroči arhiviranje točno določenega upravljanega
worktreeja v priponkah tega chata (`archive_worktree`). Arhiv shrani obnovljiv
Git posnetek lokalnih sprememb, nepotisnjenih commitov in nesledenih datotek,
ki niso ignored. Potrebne ignored podatke prej shrani ločeno. Za obnovo naroči
`restore_worktree`; obnovljena mapa ima detached HEAD, spremembe pa so v posnetku
commita, zato pred nadaljevanjem preveri stanje in ji dodeli ustrezno vejo.
Ne briši map ročno. CV in Quest map še ne arhiviraj: pripravljeni sta za prihodnje delo.
