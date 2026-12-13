# Predlog projekta TPO: osnutek besedila

Besedilo je razporejeno po poglavjih predloge `Predlog_projekta.docx`. Naslov pred vsakim razdelkom pove, kam ga prilepite. Vse v oglatih oklepajih `[...]` je treba dopolniti. Datumov ni, ker začetek projekta še ni določen. Ko ga določite, jih izračunajte iz števila delovnih dni.

---

## Naslovnica

**Polni naslov projekta:** Spletna aplikacija za avtomatizacijo prijave gostinskih ponudnikov na javni razpis za subvencionirano študentsko prehrano

**Akronim:** BonAsist *(ali drug predlog: RazpisPomoč, ŠtudBon)*

**Avtorji:** Žiga Novak, Mark Šincek, Filip Mally, Simon Korošec, Kristjan Kumlanc, Vasja Demšar

---

## Povzetek projekta

Gostinski ponudniki, ki želijo sodelovati v sistemu subvencionirane študentske prehrane, se morajo prijaviti na javni razpis. Prijava zahteva iskanje razpisne dokumentacije, ročno izpolnjevanje več obrazcev v PDF obliki ter oddajo osebno ali po pošti. Že ena napaka ali zamujen rok povzroči razveljavitev vloge in ponovitev postopka. Predlagamo spletno aplikacijo, ki ponudniku pomaga pri celotni prijavi. Podatke o ponudniku vnese enkrat, aplikacija pa samodejno izpolni zahtevane obrazce, preveri izpolnjevanje pogojev in izračuna točke. Uporabnik izpolnjene obrazce pregleda, potrdi in natisne za oddajo. Projekt poteka v treh fazah: analiza in načrtovanje, razvoj ter testiranje z dokumentacijo. Pričakovani rezultat je delujoč prototip, ki skrajša čas priprave vloge in zmanjša število napak. Tako ostane sodelovanje v sistemu dostopno tudi manjšim ponudnikom.

---

## Ozadje in motivacija

V zadnjih petih letih se je število ponudnikov študentske prehrane skoraj prepolovilo, med razlogi pa je tudi zahtevna administracija [1]. Za obdobje 2027 in 2028 bo objavljen nov javni razpis [1, 2], ki prinaša nekaj novosti in sprememb glede na letošnjega. Ciljni uporabniki zato niso le tisti, ki jim izpolnjevanje PDF obrazcev povzroča težave. Aplikacija bo koristila tudi obstoječim ponudnikom, ki se morajo na spremembe prilagoditi. Z orodjem želimo prijavo poenostaviti, da bi študenti ohranili čim večjo izbiro lokalov.

> Opozorilo: trditev o prepolovitvi števila ponudnikov dodajte z virom (npr. podatki ministrstva).

---

## Opis problema in predlagane rešitve

**Problem.** Ponudniki ročno brskajo po razpisni dokumentaciji, izpolnjujejo obrazce in jih pošiljajo po navadni pošti ali oddajo osebno. Postopek vzame veliko časa, napake pa se zlahka zgodijo. Zaradi manjše napake ali zamujenega roka je vloga neveljavna.

**Trenutno stanje.** Prijava poteka na papirju oziroma s PDF obrazci. Ponudnikom ne pomaga noben namenski program. Prvi rok razpisa je bil 11. 9. 2026, drugi rok pa je od 1. 7. 2027 do 7. 9. 2027 [1].

**Predlagana rešitev.** Spletna aplikacija z enotno bazo podatkov o ponudnikih. Podatke o podjetju pridobi iz javnih virov (bizi.si), po potrebi tudi z razčlenjevalnikom jedilnikov. Za obdelavo PDF dokumentov uporablja Python in API storitve OpenAI. Uporabnik se prijavi, vidi seznam obrazcev, ki jih mora oddati, in pregleda samodejno izpolnjene PDF-je. Aplikacija označuje, katere je že pregledal, na koncu pa jih potrdi in natisne.

**Prednosti pred obstoječim.** Podatke je treba vnesti samo enkrat. Aplikacija preveri pogoje in izračuna točke, pregled pred oddajo pa zmanjša število napak.

**Omejitev.** Aplikacija je pomoč pri izpolnjevanju. Za pravilnost podatkov v vlogi odgovarja ponudnik, zato mora vsak obrazec pred oddajo pregledati sam.

---

## Cilji projekta in predvideni rezultati

### Opis ciljev

- Razviti spletno aplikacijo, ki samodejno izpolni obrazce razpisa za študentsko prehrano.
- Omogočiti preverjanje pogojev in izračun točk.
- Uporabniku omogočiti pregled, potrditev in tiskanje izpolnjenih obrazcev.
- Dokazati uporabnost z vsaj tremi testnimi uporabniki.

### Predvideni rezultati

- Delujoč prototip aplikacije, ki iz enkrat vnesenih podatkov izpolni vse zahtevane obrazce.
- Izračun točk, ki se pri testnih primerih ujema z ročnim izračunom.
- Poročilo o testiranju z merjenjem časa priprave vloge z aplikacijo in brez nje.
- Dokumentacija in končna predstavitev.

---

## Projektni načrt

### Uvod in splošni opis

Projekt poteka v treh fazah: (1) analiza in načrtovanje, (2) razvoj in (3) testiranje in zaključek. Skozi vse faze poteka aktivnost projektnega vodenja. Delo je razdeljeno med šest članov skupine, razvojni aktivnosti pa tečejo vzporedno. Skupno traja projekt 43 delovnih dni in obsega 3,5 človek-meseca.

### Pregled faz in aktivnosti

- **Faza 1: Analiza in načrtovanje.** A1 Analiza razpisne dokumentacije in zahtev, A2 Načrt arhitekture, podatkovnega modela in uporabniškega vmesnika.
- **Faza 2: Razvoj.** A3 Zaledni sistem, A4 Podatkovni viri in razčlenjevalnik jedilnikov, A5 Spletni vmesnik.
- **Faza 3: Testiranje in zaključek.** A6 Testiranje z uporabniki, A7 Dokumentacija in zaključna predstavitev.
- **Čez celoten projekt:** A0 Projektno vodenje.

### Opis aktivnosti

Za vsako aktivnost kopirajte tabelo iz predloge. Rdeči primer (A11) zamenjajte, naslednjo prazno tabelo (A12) pa uporabite za A2. Začetek in zaključek vpišite sami.

#### A1 – Analiza razpisne dokumentacije in zahtev

**Trajanje:** 8 dni | **Obseg dela:** 0,4 ČM

- **Cilji:** Določiti funkcionalne zahteve, popis obrazcev, pogojev in meril za točkovanje.
- **Opis dela:** Člani preučijo razpisno dokumentacijo za leti 2027 in 2028, primerjajo jo z letošnjim razpisom in popišejo vse obrazce, polja in pogoje. Opredelijo uporabniške vloge in zahteve.
- **Odvisnosti in mejniki:** Prva aktivnost projekta, brez odvisnosti. Mejnik je potrjena specifikacija zahtev.
- **Rezultati:** Specifikacija zahtev (IZ 1.1).

#### A2 – Načrt arhitekture, podatkovnega modela in uporabniškega vmesnika

**Trajanje:** 7 dni | **Obseg dela:** 0,4 ČM

- **Cilji:** Določiti tehnologije, zgradbo sistema, podatkovno bazo in osnutke zaslonov.
- **Opis dela:** Izbira tehnologij, načrt baze, načrt obdelave PDF dokumentov in uporabe API-ja OpenAI ter osnutki zaslonov (prijava, seznam obrazcev, pregled).
- **Odvisnosti in mejniki:** Sledi A1. Mejnik je potrjen načrt.
- **Rezultati:** Načrt arhitekture in uporabniškega vmesnika (IZ 2.1).

#### A3 – Zaledni sistem

**Trajanje:** 15 dni | **Obseg dela:** 0,8 ČM

- **Cilji:** Implementirati bazo, samodejno izpolnjevanje PDF-jev, preverjanje pogojev in izračun točk.
- **Opis dela:** Razvoj zalednega dela v Pythonu, povezava z bazo in API-jem OpenAI ter logika točkovanja.
- **Odvisnosti in mejniki:** Sledi A2. Mejnik je delujoče samodejno izpolnjevanje vsaj enega obrazca.
- **Rezultati:** Delujoč zaledni sistem (IZ 3.1).

#### A4 – Podatkovni viri in razčlenjevalnik jedilnikov

**Trajanje:** 10 dni | **Obseg dela:** 0,4 ČM

- **Cilji:** Zagotoviti samodejno pridobivanje podatkov o ponudnikih in jedilnikih.
- **Opis dela:** Uvoz podatkov o podjetjih (bizi.si) in izdelava razčlenjevalnika jedilnikov. Preveri se tudi, ali pogoji uporabe virov to dovoljujejo, in pripravi ročni vnos kot rezervo.
- **Odvisnosti in mejniki:** Sledi A2, teče vzporedno z A3.
- **Rezultati:** Modul za uvoz podatkov (IZ 3.2).

#### A5 – Spletni vmesnik

**Trajanje:** 15 dni | **Obseg dela:** 0,6 ČM

- **Cilji:** Izdelati spletni vmesnik z uporabniško izkušnjo od prijave do tiskanja.
- **Opis dela:** Prijava, seznam vseh obrazcev za oddajo, pregled samodejno izpolnjenih PDF-jev, označevanje že pregledanih obrazcev, potrditev in tiskanje.
- **Odvisnosti in mejniki:** Sledi A2, teče vzporedno z A3 in A4. Povezava z zaledjem je mejnik.
- **Rezultati:** Delujoč spletni vmesnik (del IZ 3.1).

#### A6 – Testiranje z uporabniki

**Trajanje:** 8 dni | **Obseg dela:** 0,3 ČM

- **Cilji:** Preveriti pravilnost obrazcev in uporabnost.
- **Opis dela:** Testiranje z vsaj tremi uporabniki (npr. ponudniki), primerjava časa priprave vloge z aplikacijo in ročno, popravki napak.
- **Odvisnosti in mejniki:** Sledi A3 in A5. Mejnik je potrjen prototip.
- **Rezultati:** Poročilo o testiranju (IZ 6.1).

#### A7 – Dokumentacija in zaključna predstavitev

**Trajanje:** 5 dni | **Obseg dela:** 0,2 ČM

- **Cilji:** Zaključiti dokumentacijo in pripraviti predstavitev.
- **Odvisnosti in mejniki:** Sledi A6.
- **Rezultati:** Dokumentacija in predstavitev (IZ 7.1).

#### A0 – Projektno vodenje

**Trajanje:** 43 dni (čez ves projekt) | **Obseg dela:** 0,4 ČM

- **Cilji:** Spremljanje napredka, usklajevanje in zagotavljanje kakovosti.
- **Opis dela:** Tedenski sestanki, razdelitev nalog, spremljanje tveganj, pregled izdelkov.
- **Rezultati:** Zapisniki sestankov.

### Seznam izdelkov

| Oznaka | Naslov | Datum | Narava |
|---|---|---|---|
| IZ 1.1 | Specifikacija zahtev | [datum] | PO |
| IZ 2.1 | Načrt arhitekture in uporabniškega vmesnika | [datum] | PO |
| IZ 3.1 | Prototip spletne aplikacije | [datum] | DP |
| IZ 3.2 | Modul za uvoz podatkov in razčlenjevalnik jedilnikov | [datum] | DP |
| IZ 6.1 | Poročilo o testiranju | [datum] | PO |
| IZ 7.1 | Dokumentacija in zaključna predstavitev | [datum] | PO |

Rdečo vrstico primera zamenjajte z IZ 1.1.

### Časovni načrt

Dodajte stavek: **»Projekt traja skupno 43 delovnih dni, vloženo delo pa znaša 3,5 ČM.«**

Ganttov diagram morate narisati sami, saj mora imeti označeno kritično pot A1 → A2 → A3 → A6 → A7. A4 in A5 potekata vzporedno z A3.

### Načrt odvisnosti

V PERT diagramu prikažite zaporedje: A1 → A2 → (A3, A4, A5 vzporedno) → A6 → A7. A0 poteka ves čas. Kritična pot je A1 → A2 → A3 → A6 → A7 (8 + 7 + 15 + 8 + 5 = 43 dni).

---

## Analiza in načrt obvladovanja tveganj

| Tveganje | Učinek | Obvladovanje |
|---|---|---|
| Napačni ali nepopolni podatki v obrazcih | Vloga je neveljavna | Obvezen pregled uporabnika pred oddajo, jasen opis odgovornosti |
| Razpisni obrazci se spremenijo | Zastarele predloge | Predloge obrazcev so nastavljive, spremljanje razpisa |
| Omejitve uporabe podatkov bizi.si | Podatkov ni mogoče samodejno pridobiti | Preverjanje pogojev uporabe, ročni vnos kot rezerva |
| Napake pri razpoznavi s storitvijo OpenAI | Napačna polja | Preverjanje formatov in ročni pregled |
| Osebni in poslovni podatki (GDPR) | Kršitev zasebnosti | Hranjenje samo nujnih podatkov, možnost izbrisa |
| Razpoložljivost članov (drugi predmeti) | Zamude | Kratke vzporedne aktivnosti, tedenski pregled |

---

## Projektno vodenje

*[Dopolnite po dogovoru v skupini.]* Predlog: vodja projekta [ime], tedenski sestanki in komunikacija prek [kanal], skupno Git skladišče in seznam nalog, odločanje s soglasjem, ob nesoglasjih odloča vodja, kakovost zagotavljamo s pregledom izdelkov v skupini pred oddajo vsakega izdelka.

---

## Opis konzorcija

*[Za vsakega člana dopišite vlogo in reference, npr. pri kateri aplikaciji je že sodeloval.]* Predlog strukture: Mark Šincek (opis problema, analiza), Filip Mally (povzetek, [področje]), Žiga Novak, Simon Korošec, Kristjan Kumlanc, Vasja Demšar ([vloge]). Poudarite komplementarnost: zaledje, spletni vmesnik, podatkovni viri, testiranje.

---

## Finančni načrt projekta

Predpostavke: 2.000 € na ČM za delo, posredni stroški 20 % stroškov dela.

| Akt. | Naziv | ČM | Delo | Storitve | Investicije | Potovanja | Posredni | Skupaj |
|---|---|---|---|---|---|---|---|---|
| A0 | Projektno vodenje | 0,4 | 800,00 | 0,00 | 0,00 | 0,00 | 160,00 | 960,00 |
| A1 | Analiza zahtev | 0,4 | 800,00 | 0,00 | 0,00 | 0,00 | 160,00 | 960,00 |
| A2 | Načrt arhitekture in vmesnika | 0,4 | 800,00 | 0,00 | 0,00 | 0,00 | 160,00 | 960,00 |
| A3 | Zaledni sistem | 0,8 | 1.600,00 | 50,00 | 0,00 | 0,00 | 320,00 | 1.970,00 |
| A4 | Podatkovni viri in razčlenjevalnik | 0,4 | 800,00 | 0,00 | 0,00 | 0,00 | 160,00 | 960,00 |
| A5 | Spletni vmesnik | 0,6 | 1.200,00 | 100,00 | 0,00 | 0,00 | 240,00 | 1.540,00 |
| A6 | Testiranje z uporabniki | 0,3 | 600,00 | 0,00 | 0,00 | 0,00 | 120,00 | 720,00 |
| A7 | Dokumentacija in predstavitev | 0,2 | 400,00 | 0,00 | 0,00 | 0,00 | 80,00 | 480,00 |
| **Skupaj** | | **3,5** | **7.000,00** | **150,00** | **0,00** | **0,00** | **1.400,00** | **8.550,00** |

**Utemeljitev:** 50 € za uporabo API-ja OpenAI med razvojem (A3), 100 € za gostovanje in domeno (A5).

---

## Reference

```
[1] Vlada Republike Slovenije, »Javni razpis za izbiro ponudnikov subvencionirane študentske prehrane za leti 2027 in 2028«, gov.si. [Na spletu]. Dostopno: https://www.gov.si/zbirke/javne-objave/javni-razpis-za-izbiro-ponudnikov-subvencionirane-studentske-prehrane-za-leti-2027-in-2028/
[2] »Objavljen javni razpis za izbiro ponudnikov subvencionirane študentske prehrane za leti 2027 in 2028«, gov.si, 24. 8. 2026. [Na spletu]. Dostopno: https://www.gov.si/novice/2026-08-24-objavljen-javni-razpis-za-izbiro-ponudnikov-subvencionirane-studentske-prehrane-za-leti-2027-in-2028/
```

Dodajte datum dostopa in vir za podatek o številu ponudnikov. Rdeče primere iz predloge (Fujs, Faloutsos, Nikolaus) izbrišite.

---

## Opombe za predlogo

- Besedilo mora biti v pisavi Calibri 11.
- Rdeče primere iz predloge spremenite v črno ali jih izbrišite.
