# 05. Simbolu virknes un datnes

**16 stundas (10-063 – 10-078)** · Standarta 3. temats “Kā automātiski apstrādāt un attēlot datus?”

**Bloka mērķis:** apstrādāt tekstu ar simbolu virkņu metodēm un lasīt, pārbaudīt un rakstīt
strukturētas datnes (CSV).

**Teorija un piemēri:** [`teorija.py`](teorija.py) · **Darba fails:** [`uzdevumi.py`](uzdevumi.py)
**Pārbaudes darbi:** privātajā `sv-fv` repozitorijā
**Noslēgums:** SV5 — papīra darbs (10-078)

<!-- TABULA:SAKUMS · pēc izmaiņām: python3 bin/tabula.py 05-virknes-un-datnes/README.md && python3 bin/darbafails.py 05-virknes-un-datnes -->

| Nr. | Tēma | Sasniedzamais rezultāts | Pārbaude |
| --- | --- | --- | --- |
| 10-063 | Simbolu virkne. Indeksēšana un garums. | Piekļūst virknes simboliem pēc indeksa un nosaka virknes garumu. |  |
| 10-064 | Virknes sagriešana. Apakšvirknes iegūšana. | Iegūst virknes daļu ar sagriešanu. |  |
| 10-065 | Simbolu virkņu metodes: reģistrs, atstarpju noņemšana, aizvietošana. | Lieto virkņu metodes teksta sakārtošanai. |  |
| 10-066 | Apakšvirknes meklēšana un skaitīšana. | Pārbauda, vai virknē ir dotā apakšvirkne, un atrod tās pozīciju. |  |
| 10-067 | Praktikums: teksta apstrāde. | Patstāvīgi apstrādā tekstu, izmantojot virkņu metodes. | **FV9** (dators) |
| 10-068 | Virknes sadalīšana un savienošana. | Sadala virkni sarakstā ar `split()` un savieno sarakstu virknē ar `join()`. |  |
| 10-069 | Virknes apstaigāšana ar ciklu. Simbolu apstrāde. | Apstaigā virkni ar ciklu un apstrādā katru simbolu. |  |
| 10-070 | Virknes veidošana un formatēta izvade. | Veido formatētu izvadi ar f-virknēm, izlīdzinot kolonnas. |  |
| 10-071 | Teksta datnes lasīšana. | Atver datni, nolasa tās saturu un aizver to. |  |
| 10-072 | Datnes rakstīšana un papildināšana. | Ieraksta datus datnē un papildina esošu datni. |  |
| 10-073 | Strukturētas datnes. CSV formāts. | Nolasa CSV datni un pārveido tās saturu sarakstā vai vārdnīcā. |  |
| 10-074 | Datu saglabāšana CSV formātā. | Saglabā apstrādātos datus CSV datnē turpmākai izmantošanai. |  |
| 10-075 | Datu validācija. Trūkstošas un nederīgas vērtības. | Pārbauda datu derīgumu un apstrādā trūkstošas vērtības. | **FV10** (papīrs) |
| 10-076 | Praktikums: datu ieguve, apstrāde un saglabāšana. | Nolasa datus no datnes, apstrādā tos un saglabā rezultātu. |  |
| 10-077 | Virknes un datnes: atkārtojums. Kods ar roku. | Atkārto bloka jēdzienus un vingrinās rakstīt kodu ar roku. |  |
| 10-078 | Pārbaudes darbs: simbolu virknes, datnes, CSV. | Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā. | **SV5** |

<!-- TABULA:BEIGAS -->

---

## 10-063 · Simbolu virkne
`prakse` · `teorija.py` §1

**Tēma:** Simbolu virkne. Indeksēšana un garums.
**SR:** Piekļūst virknes simboliem pēc indeksa un nosaka virknes garumu.
**Standarts:** T.O.2.4.14. · T.Li.2.

**Gaita**
- 5' — virkne ir simbolu saraksts; kas kopīgs ar 04. bloku
- 10' — demo §1: indeksi, `len()`, negatīvie indeksi, virkni mainīt nevar
- 20' — uzdevumi
- 5' — kāpēc `s[0] = "A"` nestrādā

**Uzdevumi**
1. Dots `s = "Programmesana"`. Izvadi pirmo, pēdējo un ceturto simbolu.
2. Izvadi virknes garumu un priekšpēdējo simbolu.
3. Programma prasa vārdu un izvada tā pirmo burtu.
4. Programma prasa vārdu un izvada katru burtu jaunā rindā.
5. ★ Programma prasa vārdu un izvada to ar atstarpēm starp burtiem: `A n n a`.

**Mājasdarbs:** 4. uzdevums

## 10-064 · Sagriešana
`prakse` · `teorija.py` §2

**Tēma:** Virknes sagriešana. Apakšvirknes iegūšana.
**SR:** Iegūst virknes daļu ar sagriešanu.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — atkārtojums no 04. bloka: sagriešana sarakstiem strādā tāpat
- 10' — demo §2: `s[:4]`, `s[-3:]`, `s[::-1]`
- 20' — uzdevumi
- 5' — kā pārbaudīt, vai vārds ir palindroms vienā rindā

**Uzdevumi**
6. Dots `s = "DatuStrukturas"`. Izvadi pirmos 4 simbolus, pēdējos 5 un katru otro.
7. Izvadi virkni apgrieztā secībā.
8. Programma prasa vārdu un izvada to bez pirmā un pēdējā burta.
9. Programma prasa e-pastu un izvada to, kas ir pirms `@`.
10. ★ Programma pārbauda, vai ievadītais vārds ir palindroms.

**Mājasdarbs:** 8. uzdevums

## 10-065 · Virkņu metodes
`prakse` · `teorija.py` §3

**Tēma:** Simbolu virkņu metodes: reģistrs, atstarpju noņemšana, aizvietošana.
**SR:** Lieto virkņu metodes teksta sakārtošanai.
**Standarts:** T.O.2.4.14. · T.O.2.4.10.

**Gaita**
- 5' — kāpēc `"Anna" == "anna"` ir aplams un kāpēc tā ir problēma
- 10' — demo §3: `upper`, `lower`, `strip`, `replace`, `capitalize`
- 20' — uzdevumi
- 5' — metodes atgriež jaunu virkni, veco nemaina

**Uzdevumi**
11. Programma prasa vārdu un izvada to ar lielajiem un ar mazajiem burtiem.
12. Programma prasa lietotājvārdu, noņem liekās atstarpes un pārvērš mazajos burtos.
13. Programma prasa teikumu un aizvieto visus vārda `slikti` gadījumus ar `labi`.
14. Programma prasa vārdu un izvada to ar pirmo lielo burtu, pārējiem mazajiem.
15. ★ Programma pārbauda, vai divi ievadītie vārdi ir vienādi, neņemot vērā burtu reģistru
   un liekās atstarpes.

**Mājasdarbs:** 12. uzdevums

## 10-066 · Meklēšana virknē
`prakse` · `teorija.py` §4

**Tēma:** Apakšvirknes meklēšana un skaitīšana.
**SR:** Pārbauda, vai virknē ir dotā apakšvirkne, un atrod tās pozīciju.
**Standarts:** T.O.2.4.19. · T.O.2.4.14.

**Gaita**
- 5' — kā pārbaudīt, vai e-pastā ir @
- 10' — demo §4: `in`, `find`, `count`, `startswith`, `endswith`
- 20' — uzdevumi
- 5' — ar ko `find` atšķiras no `index`

**Uzdevumi**
16. Programma prasa teikumu un pārbauda, vai tajā ir vārds `Python`.
17. Programma saskaita, cik reižu teikumā parādās burts `a`.
18. Programma prasa e-pastu un pārbauda, vai tajā ir `@` un punkts.
19. Programma prasa datnes nosaukumu un pasaka, vai tas beidzas ar `.csv`.
20. ★ Programma saskaita, cik teikumā ir patskaņu un cik līdzskaņu.

**Mājasdarbs:** 18. uzdevums

## 10-067 · Praktikums: virknes
`prakse` · FV9 (dators)

**Tēma:** Praktikums: teksta apstrāde.
**SR:** Patstāvīgi apstrādā tekstu, izmantojot virkņu metodes.
**Standarts:** T.O.2.4.14. · T.O.2.4.8.

**Gaita**
- 5' — uzdevumu nolasīšana
- 20' — patstāvīgs darbs
- 15' — **FV9** pie datora

**Uzdevumi**
21. **Paroles pārbaude.** Programma pārbauda, vai parole ir vismaz 8 simbolus gara, satur
   vismaz vienu ciparu un vismaz vienu lielo burtu. Katrai neizpildītai prasībai izvada
   atsevišķu paziņojumu.
22. **Vārda formatēšana.** Programma prasa pilnu vārdu ar liekām atstarpēm un dažādiem
   burtiem un izvada to sakārtotu: `anna   KALNIŅA ` → `Anna Kalniņa`.
23. ★ **Iniciāļi.** Programma prasa pilnu vārdu un izvada iniciāļus: `Anna Marija Kalniņa`
   → `A. M. K.`

**Mājasdarbs:** pabeigt 21. uzdevumu

## 10-068 · split un join
`prakse` · `teorija.py` §5

**Tēma:** Virknes sadalīšana un savienošana.
**SR:** Sadala virkni sarakstā ar `split()` un savieno sarakstu virknē ar `join()`.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — kā no `"12,4,23"` iegūt trīs skaitļus
- 10' — demo §5: `split()`, `split(",")`, `join()`
- 20' — uzdevumi
- 5' — kāpēc pēc `split` elementi joprojām ir teksts

**Uzdevumi**
24. Programma prasa teikumu un izvada, cik tajā ir vārdu.
25. Programma prasa teikumu un izvada katru vārdu jaunā rindā.
26. Dots `"12,4,23,9,31"`. Izveido skaitļu sarakstu un aprēķini summu.
27. Programma prasa vārdus, atdalītus ar komatu, un izvada tos, savienotus ar ` — `.
28. ★ Programma prasa teikumu un izvada to ar vārdiem pretējā secībā.

**Mājasdarbs:** 26. uzdevums

## 10-069 · Cikls pa virkni
`prakse` · `teorija.py` §6

**Tēma:** Virknes apstaigāšana ar ciklu. Simbolu apstrāde.
**SR:** Apstaigā virkni ar ciklu un apstrādā katru simbolu.
**Standarts:** T.O.2.4.14. · T.O.2.4.13.

**Gaita**
- 5' — atkārtojums: cikls pa sarakstu
- 10' — demo §6: `for simbols in teksts`, jaunas virknes veidošana
- 20' — uzdevumi
- 5' — burtu biežums ar vārdnīcu — sasaiste ar 04. bloku

**Uzdevumi**
29. Izvadi katru virknes simbolu ar tā indeksu.
30. Saskaiti, cik virknē ir ciparu.
31. Izveido jaunu virkni bez patskaņiem.
32. Saskaiti burtu biežumu ar vārdnīcu un izvadi rezultātu.
33. ★ Programma šifrē tekstu, katru burtu aizvietojot ar nākamo alfabētā.

**Mājasdarbs:** 31. uzdevums

## 10-070 · Formatēta izvade
`prakse` · `teorija.py` §7

**Tēma:** Virknes veidošana un formatēta izvade.
**SR:** Veido formatētu izvadi ar f-virknēm, izlīdzinot kolonnas.
**Standarts:** T.V.2.3.6. · T.O.2.4.13.

**Gaita**
- 5' — kāpēc tabula ar nevienādām kolonnām ir grūti lasāma
- 10' — demo §7: `:.2f`, `:>10`, `:<10`, `:^10`
- 20' — uzdevumi
- 5' — informācijas dizains: kāpēc izlīdzināšana nav skaistuma jautājums

**Uzdevumi**
34. Izvadi trīs preču nosaukumus un cenas izlīdzinātās kolonnās.
35. Izvadi reizināšanas tabulu ar vienādi platām kolonnām.
36. Izvadi atzīmju sarakstu ar procentiem, noapaļotiem līdz vienam ciparam.
37. Uzraksti funkciju `izvadi_rindu(nosaukums, vertiba)`, kas izvada izlīdzinātu rindu.
38. ★ Izvadi datu tabulu ar galveni un atdalītājsvītru, kuras garums pielāgojas kolonnu platumam.

**Mājasdarbs:** 36. uzdevums

## 10-071 · Datnes lasīšana
`prakse` · `teorija.py` §8

**Tēma:** Teksta datnes lasīšana.
**SR:** Atver datni, nolasa tās saturu un aizver to.
**Standarts:** T.O.2.4.14. · T.Li.2.

**Gaita**
- 5' — kur programmas dati paliek pēc programmas aizvēršanas?
- 10' — demo §8: `open()`, `with`, `read()`, `readlines()`, `encoding="utf-8"`
- 20' — uzdevumi
- 5' — kāpēc `with` ir labāk nekā `open` un `close`

**Uzdevumi**
39. Izveido datni `dati.txt` ar piecām rindām un nolasi to, izvadot saturu.
40. Nolasi datni un izvadi katru rindu ar kārtas numuru.
41. Saskaiti, cik rindu ir datnē.
42. Izvadi tikai tās rindas, kas garākas par 20 simboliem.
43. ★ Nolasi datni un izvadi tās garāko rindu.

**Mājasdarbs:** 41. uzdevums

## 10-072 · Datnes rakstīšana
`prakse` · `teorija.py` §9

**Tēma:** Datnes rakstīšana un papildināšana.
**SR:** Ieraksta datus datnē un papildina esošu datni.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — `"w"` dzēš visu; `"a"` pievieno beigās. Kļūda te maksā dārgi
- 10' — demo §9: `write()`, `"\n"`, režīmi `r`, `w`, `a`
- 20' — uzdevumi
- 5' — kāpēc vienmēr jāraksta `encoding="utf-8"`

**Uzdevumi**
44. Uzraksti programmu, kas izveido datni un ieraksta tajā trīs rindas.
45. Programma prasa vārdus, līdz ievadīts tukšs teksts, un saglabā tos datnē.
46. Programma papildina esošu datni ar vienu jaunu rindu, nedzēšot iepriekšējās.
47. Programma nolasa datni, pievieno rindu numurus un ieraksta rezultātu jaunā datnē.
48. ★ Programma nolasa datni, sakārto rindas alfabētiski un pārraksta datni.

**Mājasdarbs:** 46. uzdevums

## 10-073 · CSV datnes lasīšana
`prakse` · `teorija.py` §10

**Tēma:** Strukturētas datnes. CSV formāts.
**SR:** Nolasa CSV datni un pārveido tās saturu sarakstā vai vārdnīcā.
**Standarts:** T.O.2.4.14. · T.V.2.3.3.

**Gaita**
- 5' — atveram CSV gan koda redaktorā, gan izklājlapā: viens un tas pats fails
- 10' — demo §10: rinda → `split(",")` → saraksts; galvenes rinda
- 20' — uzdevumi
- 5' — kas notiek, ja datos pašos ir komats

**Uzdevumi**
49. Nolasi `skoleni.csv` un izvadi katra skolēna vārdu.
50. Aprēķini vidējo atzīmi no CSV datnes.
51. Izvadi tikai tos ierakstus, kuru atzīme ir virs vidējās.
52. Pārveido CSV datni vārdnīcu sarakstā un izvadi vienu ierakstu.
53. ★ Nolasi divas CSV datnes un izvadi apvienotu sarakstu.

**Mājasdarbs:** 51. uzdevums

## 10-074 · CSV datnes rakstīšana
`prakse`

**Tēma:** Datu saglabāšana CSV formātā.
**SR:** Saglabā apstrādātos datus CSV datnē turpmākai izmantošanai.
**Standarts:** T.O.2.4.14. · T.V.2.3.6.

**Gaita**
- 5' — kāpēc rezultātu vērts saglabāt CSV, nevis TXT
- 10' — galvenes rinda, atdalītājs, rindas beigas
- 20' — uzdevumi
- 5' — atveram rezultātu izklājlapā un uzzīmējam diagrammu

**Uzdevumi**
54. Programma prasa trīs skolēnu vārdus un atzīmes un saglabā tos CSV datnē ar galveni.
55. Programma nolasa CSV, aprēķina katram procentus un saglabā jaunā CSV datnē.
56. Atver izveidoto datni izklājlapā un izveido diagrammu.
57. ★ Programma apvieno divas CSV datnes vienā, saglabājot tikai vienu galvenes rindu.

**Mājasdarbs:** 55. uzdevums

## 10-075 · Datu validācija un trūkstoši dati
`jaukta` · FV10 (papīrs)

**Tēma:** Datu validācija. Trūkstošas un nederīgas vērtības.
**SR:** Pārbauda datu derīgumu un apstrādā trūkstošas vērtības.
**Standarts:** T.V.2.3.5. · T.Li.2.

**Gaita**
- 15' — **FV10** uz papīra, datori vēl aizvērti
- 10' — kas ir Null vērtība; kā izskatās “tukšs” CSV laukā; kāpēc `int("")` avarē
- 15' — uzdevumi

**Uzdevumi**
58. Nolasi CSV datni, kurā daļai ierakstu trūkst atzīmes, un izvadi, cik ierakstu ir nepilnīgi.
59. Aprēķini vidējo atzīmi, izlaižot ierakstus bez atzīmes.
60. Uzraksti funkciju `ir_derigs_pasta_indekss(teksts)`, kas pārbauda, vai teksts sastāv no
   `LV-` un četriem cipariem.
61. ★ Uzraksti funkciju, kas pārbauda visu CSV datni un atgriež nederīgo rindu numurus.

**Mājasdarbs:** 60. uzdevums

## 10-076 · Praktikums: datu apstrāde no datnes
`prakse`

**Tēma:** Praktikums: datu ieguve, apstrāde un saglabāšana.
**SR:** Nolasa datus no datnes, apstrādā tos un saglabā rezultātu.
**Standarts:** T.O.2.4.14. · T.V.2.3.6.

**Gaita**
- 5' — uzdevuma nolasīšana
- 30' — patstāvīgs darbs
- 5' — kam sanāca, kam nesanāca, un kur bija problēma

**Uzdevumi**
62. **Laikapstākļu atskaite.** Dota CSV datne ar 30 dienu temperatūrām. Programma izvada
   vidējo, augstāko un zemāko temperatūru, cik dienās bija zem nulles, un saglabā
   kopsavilkumu jaunā datnē.
63. ★ Papildini programmu tā, lai tā izvada arī garāko nepārtraukto sala dienu virkni.

**Mājasdarbs:** pabeigt

## 10-077 · Atkārtojums pirms pārbaudes darba
`jaukta`

**Tēma:** Virknes un datnes: atkārtojums. Kods ar roku.
**SR:** Atkārto bloka jēdzienus un vingrinās rakstīt kodu ar roku.
**Standarts:** viss bloks

**Gaita**
- 10' — kopīgi: sagriešana, `split`, datnes režīmi — kur klase kļūdījās visbiežāk
- 20' — **burtnīcā**, bez datora: trīs uzdevumi
- 10' — pārbaudām kopā uz tāfeles

**Uzdevumi**
64. Burtnīcā: dots kods ar sagriešanu un `split` — pieraksti izvadi.
65. Burtnīcā: uzraksti programmu, kas saskaita vārdu skaitu teikumā, neizmantojot `split`.
66. Burtnīcā: uzraksti programmu, kas nolasa datni un izvada rindu skaitu.
67. ★ Burtnīcā: uzraksti funkciju, kas pārbauda, vai teksts satur tikai ciparus, neizmantojot
   `isdigit()`.

**Mājasdarbs:** gatavoties SV5

## 10-078 · Pārbaudes darbs
`pārbaudes darbs`

**Tēma:** Pārbaudes darbs: simbolu virknes, datnes, CSV.
**SR:** Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā.
**Standarts:** viss bloks

**Gaita**
- 40' — darbs uz papīra, datori aizvērti; kods jāraksta ar roku

**Materiāli:** SV5 — divi varianti, papīra darbs (skat. `kurss/vertesana.md`)

**Mājasdarbs:** —

---

## Metodiskās piezīmes

- **Virkne ir gandrīz saraksts.** Indeksēšana un sagriešana strādā tieši tāpat, tāpēc
  10-063 un 10-064 var iet ātri — bet obligāti jāparāda atšķirība: virkni mainīt nevar,
  metodes atgriež jaunu virkni.
- **`split()` rezultāts ir teksts.** Pēc `"12,4".split(",")` elementi joprojām ir `str`.
  Aizmirsta `int()` pārveide ir šī bloka biežākā kļūda datu apstrādes uzdevumos.
- **Datnes režīms `"w"` dzēš visu saturu.** Pirms 10-072 vērts likt katram izveidot testa
  datni, ar kuru nav žēl eksperimentēt. Reāla mājasdarba pazaudēšana ir slikts mācību brīdis.
- **`encoding="utf-8"` vienmēr.** Bez tā garumzīmes datnēs sabojāsies, un skolēni to
  uztvers kā savu kļūdu.
- **CSV savieno visu bloku ar 04.** Rinda no datnes → `split` → saraksts → vārdnīca →
  apstrāde. Tas ir tas pats ceļš, ko skolēni ies 11. klasē ar datubāzēm.
