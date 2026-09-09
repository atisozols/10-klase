# 04. Saraksti un vārdnīcas

**18 stundas (10-045 – 10-062)** · Standarta 3. temats “Kā automātiski apstrādāt un attēlot datus?”

**Bloka mērķis:** izvēlēties uzdevumam piemērotu datu struktūru — sarakstu vai vārdnīcu —
un apstrādāt tajā glabātos datus ar cikliem un pamatalgoritmiem.

**Teorija un piemēri:** [`teorija.py`](teorija.py) · **Darba fails:** [`uzdevumi.py`](uzdevumi.py)
**Pārbaudes darbi:** privātajā `sv-fv` repozitorijā
**Noslēgums:** SV4 — papīra darbs (10-062)

<!-- TABULA:SAKUMS · pēc izmaiņām: python3 bin/tabula.py 04-saraksti-un-vardnicas/README.md && python3 bin/darbafails.py 04-saraksti-un-vardnicas -->

| Nr. | Tēma | Sasniedzamais rezultāts | Pārbaude |
| --- | --- | --- | --- |
| 10-045 | Saraksta jēdziens. Saraksta izveide un elementu indeksēšana. | Izveido sarakstu un piekļūst tā elementiem pēc indeksa. |  |
| 10-046 | Elementu pievienošana, ievietošana un izņemšana. | Papildina un maina sarakstu ar `append`, `insert`, `remove` un `pop`. |  |
| 10-047 | Saraksta sagriešana (slicing). | Iegūst saraksta daļu ar sagriešanu, norādot robežas un soli. |  |
| 10-048 | Saraksta apstaigāšana ar ciklu. | Apstaigā sarakstu ar `for` ciklu un apstrādā katru elementu. |  |
| 10-049 | Praktikums: sarakstu apstrāde. | Patstāvīgi apstrādā sarakstā glabātus datus un izvada rezultātu. | **FV7** (dators) |
| 10-050 | Elementa meklēšana sarakstā. | Pārbauda, vai elements ir sarakstā, un atrod tā pozīciju. |  |
| 10-051 | Minimums, maksimums, summa un vidējais saraksta elementiem. | Realizē pamatalgoritmus gan ar ciklu, gan ar iebūvētajām funkcijām. |  |
| 10-052 | Saraksta kārtošana ar `sort()` un `sorted()`. | Sakārto sarakstu un skaidro atšķirību starp `sort()` un `sorted()`. |  |
| 10-053 | Saraksta veidošana ciklā no lietotāja ievades. | Uzkrāj lietotāja ievadītos datus sarakstā un apstrādā tos pēc ievades beigām. |  |
| 10-054 | Ligzdoti saraksti. Tabulas veida dati. | Glabā tabulas veida datus ligzdotā sarakstā un piekļūst tiem ar diviem indeksiem. |  |
| 10-055 | Vārdnīcas jēdziens. Atslēga un vērtība. | Izveido vārdnīcu un piekļūst vērtībai pēc atslēgas. |  |
| 10-056 | Ierakstu pievienošana, mainīšana un dzēšana vārdnīcā. | Papildina un maina vārdnīcu; pārbauda atslēgas esamību. |  |
| 10-057 | Vārdnīcas apstaigāšana ar ciklu. | Apstaigā vārdnīcu un apstrādā gan atslēgas, gan vērtības. |  |
| 10-058 | Biežuma skaitīšana ar vārdnīcu. | Saskaita elementu biežumu, izmantojot vārdnīcu. |  |
| 10-059 | Praktikums: vārdnīcu lietošana. | Patstāvīgi izvēlas un lieto vārdnīcu datu apstrādes uzdevumā. | **FV8** (papīrs) |
| 10-060 | Datu struktūras izvēle uzdevumam. | Izvēlas uzdevumam piemērotu datu struktūru un pamato izvēli. |  |
| 10-061 | Saraksti un vārdnīcas: atkārtojums. Kods ar roku. | Atkārto bloka jēdzienus un vingrinās rakstīt kodu ar roku. |  |
| 10-062 | Pārbaudes darbs: saraksti, vārdnīcas, datu apstrādes algoritmi. | Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā. | **SV4** |

<!-- TABULA:BEIGAS -->

---

## 10-045 · Saraksts
`prakse` · `teorija.py` §1

**Tēma:** Saraksta jēdziens. Saraksta izveide un elementu indeksēšana.
**SR:** Izveido sarakstu un piekļūst tā elementiem pēc indeksa.
**Standarts:** T.O.2.4.14. · T.Li.2.

**Gaita**
- 5' — kā glabāt 30 skolēnu atzīmes? 30 mainīgie?
- 10' — demo §1: saraksts, indeksi no 0, negatīvie indeksi, `len()`
- 20' — uzdevumi
- 5' — kāpēc pēdējā elementa indekss ir `len(s) - 1`

**Uzdevumi**
1. Izveido sarakstu ar sešiem skaitļiem. Izvadi pirmo, pēdējo un trešo elementu.
2. Izvadi saraksta garumu un priekšpēdējo elementu.
3. Izveido sarakstu ar piecu skolēnu vārdiem un izvadi katru atsevišķā rindā ar kārtas numuru.
4. Dots `s = [4, 8, 15, 16, 23, 42]`. Izvadi pirmā un pēdējā elementa summu.
5. ★ Izvadi sarakstu apgrieztā secībā, neizmantojot `reverse()` vai sagriešanu.

**Mājasdarbs:** 3. uzdevums

## 10-046 · Saraksta izmaiņas
`prakse` · `teorija.py` §2

**Tēma:** Elementu pievienošana, ievietošana un izņemšana.
**SR:** Papildina un maina sarakstu ar `append`, `insert`, `remove` un `pop`.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — atkārtojums: indeksi
- 10' — demo §2: `append`, `insert`, `remove`, `pop`, `del`
- 20' — uzdevumi
- 5' — kas notiek, ja izņem elementu, kura nav

**Uzdevumi**
6. Sākumā `s = [1, 3, 7]`. Pievieno beigās 11, ievieto 5 pozīcijā 1, izņem pēdējo elementu.
   Izvadi sarakstu pēc katras darbības.
7. Programma prasa piecus vārdus un pievieno tos sarakstam. Izvadi sarakstu.
8. Programma prasa vārdu un izņem to no saraksta, ja tas tur ir; citādi izvada paziņojumu.
9. Izveido tukšu sarakstu un ar ciklu pievieno tam skaitļu kvadrātus no 1 līdz 10.
10. ★ Programma izņem no saraksta visus pāra skaitļus. Uzmanies: ja izņem elementus ciklā,
   daļa var palikt neapstrādāta — pieraksti komentārā, kāpēc.

**Mājasdarbs:** 9. uzdevums

## 10-047 · Sagriešana
`prakse` · `teorija.py` §3

**Tēma:** Saraksta sagriešana (slicing).
**SR:** Iegūst saraksta daļu ar sagriešanu, norādot robežas un soli.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — kā paņemt pirmos trīs elementus bez cikla
- 10' — demo §3: `s[1:4]`, `s[:3]`, `s[2:]`, `s[::2]`, `s[::-1]`
- 20' — uzdevumi
- 5' — kāpēc `s[1:4]` neiekļauj ceturto elementu

**Uzdevumi**
11. Dots `s = [1, 3, 7, 2, 8, 2, 7, 2]`. Izvadi: elementus no indeksa 2 līdz 5 ieskaitot;
   no sākuma līdz indeksam 3; no indeksa 4 līdz beigām.
12. Izvadi katru otro elementu.
13. Izvadi sarakstu apgrieztā secībā, izmantojot sagriešanu.
14. Izvadi pēdējos trīs elementus, nezinot saraksta garumu.
15. ★ Sadali sarakstu divās aptuveni vienādās daļās un izvadi abas.

**Mājasdarbs:** 12. uzdevums

## 10-048 · Cikls pa sarakstu
`prakse` · `teorija.py` §4

**Tēma:** Saraksta apstaigāšana ar ciklu.
**SR:** Apstaigā sarakstu ar `for` ciklu un apstrādā katru elementu.
**Standarts:** T.O.2.4.14. · T.O.2.4.13.

**Gaita**
- 5' — divi veidi: pa elementiem vai pa indeksiem
- 10' — demo §4: `for x in s` pret `for i in range(len(s))`; kad vajag indeksu
- 20' — uzdevumi
- 5' — kurš veids lasāmāks un kāpēc

**Uzdevumi**
16. Izvadi katru saraksta elementu jaunā rindā.
17. Izvadi katru elementu kopā ar tā indeksu formātā `0: 4`.
18. Aprēķini saraksta elementu summu ar ciklu (bez `sum()`).
19. Saskaiti, cik sarakstā ir elementu, kas lielāki par 10.
20. Izveido jaunu sarakstu, kurā katrs elements ir divreiz lielāks par sākotnējo.
21. ★ Izvadi tikai tos elementus, kuri ir lielāki par saraksta vidējo vērtību.

**Mājasdarbs:** 19. uzdevums

## 10-049 · Praktikums: saraksti
`prakse` · FV7 (dators)

**Tēma:** Praktikums: sarakstu apstrāde.
**SR:** Patstāvīgi apstrādā sarakstā glabātus datus un izvada rezultātu.
**Standarts:** T.O.2.4.14. · T.O.2.4.8.

**Gaita**
- 5' — uzdevumu nolasīšana
- 20' — patstāvīgs darbs
- 15' — **FV7** pie datora

**Uzdevumi**
22. **Atzīmju analīze.** Programma prasa 10 atzīmes, saglabā tās sarakstā un izvada vidējo,
   augstāko, zemāko un cik ir nepietiekamas (zem 4).
23. **Iepirkumu grozs.** Programma pieņem preču cenas, līdz ievadīts 0, un izvada kopsummu,
   preču skaitu un dārgāko preci.
24. ★ **Bez atkārtojumiem.** Programma izveido jaunu sarakstu, kurā katra vērtība parādās
   tikai vienu reizi, saglabājot pirmās parādīšanās secību.

**Mājasdarbs:** pabeigt 22. uzdevumu

## 10-050 · Meklēšana sarakstā
`prakse` · `teorija.py` §5

**Tēma:** Elementa meklēšana sarakstā.
**SR:** Pārbauda, vai elements ir sarakstā, un atrod tā pozīciju.
**Standarts:** T.O.2.4.19. · T.O.2.4.16.

**Gaita**
- 5' — kā dators meklē, ja nevar visu redzēt uzreiz
- 10' — demo §5: `in`, `index()`, meklēšana ar ciklu un `break`
- 20' — uzdevumi
- 5' — cik salīdzinājumu vajag sliktākajā gadījumā?

**Uzdevumi**
25. Programma prasa skaitli un pasaka, vai tas ir sarakstā.
26. Programma izvada meklētā elementa indeksu vai `-1`, ja tā nav.
27. Programma saskaita, cik reižu dotā vērtība parādās sarakstā.
28. Programma atrod pirmo elementu, kas lielāks par 100, un apstājas.
29. ★ Programma atrod **visas** pozīcijas, kurās parādās dotā vērtība.

**Mājasdarbs:** 27. uzdevums

## 10-051 · Pamatalgoritmi ar sarakstu
`prakse` · `teorija.py` §6

**Tēma:** Minimums, maksimums, summa un vidējais saraksta elementiem.
**SR:** Realizē pamatalgoritmus gan ar ciklu, gan ar iebūvētajām funkcijām.
**Standarts:** T.O.2.4.16. · T.O.2.4.10.

**Gaita**
- 5' — atkārtojums no 02. bloka: min/max meklēšanas sākumvērtība
- 10' — demo §6: `sum`, `min`, `max`, `len` un tas pats ar ciklu
- 20' — uzdevumi
- 5' — kad izmantot iebūvēto, kad rakstīt pašam

**Uzdevumi**
30. Atrodi saraksta lielāko un mazāko elementu ar ciklu, tad pārbaudi ar `max()` un `min()`.
31. Aprēķini vidējo vērtību un izvadi to ar diviem cipariem aiz komata.
32. Atrodi lielākā elementa indeksu.
33. Aprēķini, cik elementi ir virs vidējā.
34. ★ Atrodi otro lielāko elementu vienā ciklā, neizmantojot kārtošanu.

**Mājasdarbs:** 32. uzdevums

## 10-052 · Kārtošana
`prakse` · `teorija.py` §7

**Tēma:** Saraksta kārtošana ar `sort()` un `sorted()`.
**SR:** Sakārto sarakstu un skaidro atšķirību starp `sort()` un `sorted()`.
**Standarts:** T.O.2.4.19. · T.O.2.4.16.

**Gaita**
- 5' — kāpēc sakārtotos datos ir vieglāk meklēt
- 10' — demo §7: `sort()` maina pašu sarakstu, `sorted()` atgriež jaunu; `reverse=True`
- 20' — uzdevumi
- 5' — cik darbību veic kārtošana? Kāpēc tā ir dārgāka par meklēšanu?

**Uzdevumi**
35. Sakārto skaitļu sarakstu augošā un dilstošā secībā.
36. Sakārto vārdu sarakstu alfabētiski.
37. Parādi atšķirību: izmanto `sort()` un `sorted()` un izvadi sākotnējo sarakstu pēc katras.
38. Atrodi trīs lielākos elementus, izmantojot kārtošanu.
39. ★ Realizē burbuļkārtošanu ar diviem ligzdotiem cikliem un salīdzini rezultātu ar `sorted()`.

**Mājasdarbs:** 38. uzdevums

## 10-053 · Saraksta veidošana no ievades
`prakse`

**Tēma:** Saraksta veidošana ciklā no lietotāja ievades.
**SR:** Uzkrāj lietotāja ievadītos datus sarakstā un apstrādā tos pēc ievades beigām.
**Standarts:** T.O.2.4.14. · T.V.2.3.5.

**Gaita**
- 5' — kāpēc dati vispirms jāsavāc un tikai tad jāapstrādā
- 10' — divi paņēmieni: zināms skaits un sentinel vērtība
- 20' — uzdevumi
- 5' — ko darīt, ja lietotājs neievada neko

**Uzdevumi**
40. Programma prasa `n` un tad `n` skaitļus, saglabā tos sarakstā un izvada summu.
41. Programma pieņem skaitļus, līdz ievadīts 0, un izvada tos sakārtotus.
42. Programma prasa vārdus, līdz ievadīts tukšs teksts, un izvada garāko vārdu.
43. Papildini 41. uzdevumu ar ievades validāciju.
44. ★ Programma prasa skaitļus un uzreiz ievieto katru pareizajā vietā, lai saraksts vienmēr
   būtu sakārtots — bez `sort()`.

**Mājasdarbs:** 42. uzdevums

## 10-054 · Saraksts sarakstā
`prakse` · `teorija.py` §8

**Tēma:** Ligzdoti saraksti. Tabulas veida dati.
**SR:** Glabā tabulas veida datus ligzdotā sarakstā un piekļūst tiem ar diviem indeksiem.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — kā glabāt visas klases visu priekšmetu atzīmes?
- 10' — demo §8: `tabula[1][2]`, cikls ar diviem indeksiem
- 20' — uzdevumi
- 5' — kur šādi dati sastopami ikdienā (izklājlapas)

**Uzdevumi**
45. Izveido 3×3 tabulu un izvadi to rindās.
46. Izvadi tabulas otrās rindas trešo elementu.
47. Aprēķini katras rindas summu.
48. Aprēķini visas tabulas kopsummu.
49. ★ Atrodi tabulas lielāko elementu un tā pozīciju (rinda un kolonna).

**Mājasdarbs:** 47. uzdevums

## 10-055 · Vārdnīca
`prakse` · `teorija.py` §9

**Tēma:** Vārdnīcas jēdziens. Atslēga un vērtība.
**SR:** Izveido vārdnīcu un piekļūst vērtībai pēc atslēgas.
**Standarts:** T.O.2.4.14. · T.Li.2.

**Gaita**
- 5' — kā atrast Annas atzīmi sarakstā? Un vārdnīcā?
- 10' — demo §9: `{atslēga: vērtība}`, piekļuve, `get()`
- 20' — uzdevumi
- 5' — kad saraksts, kad vārdnīca

**Uzdevumi**
50. Izveido vārdnīcu ar trim augļiem un to cenām. Izvadi viena augļa cenu.
51. Izveido vārdnīcu ar skolēnu vārdiem un atzīmēm. Izvadi konkrēta skolēna atzīmi.
52. Programma prasa vārdu un izvada tā atzīmi vai paziņojumu, ka tāda skolēna nav.
53. Izmanto `get()` ar noklusējuma vērtību un salīdzini ar tiešo piekļuvi.
54. ★ Izveido vārdnīcu, kurā vērtība ir saraksts (skolēns un visas viņa atzīmes), un izvadi
   viena skolēna vidējo atzīmi.

**Mājasdarbs:** 52. uzdevums

## 10-056 · Vārdnīcas izmaiņas
`prakse` · `teorija.py` §10

**Tēma:** Ierakstu pievienošana, mainīšana un dzēšana vārdnīcā.
**SR:** Papildina un maina vārdnīcu; pārbauda atslēgas esamību.
**Standarts:** T.O.2.4.14.

**Gaita**
- 5' — kas notiek, ja pievieno jau esošu atslēgu?
- 10' — demo §10: pievienošana, maiņa, `del`, `in`
- 20' — uzdevumi
- 5' — kāpēc atslēgas ir unikālas

**Uzdevumi**
55. Pievieno vārdnīcai jaunu ierakstu un izvadi rezultātu.
56. Nomaini esoša ieraksta vērtību.
57. Dzēs ierakstu, iepriekš pārbaudot, vai atslēga eksistē.
58. Programma prasa preces nosaukumu un cenu un pievieno to cenrādim; ja prece jau ir,
   atjauno cenu un paziņo par to.
59. ★ Programma apvieno divas vārdnīcas; ja atslēga sakrīt, saglabā lielāko vērtību.

**Mājasdarbs:** 58. uzdevums

## 10-057 · Cikls pa vārdnīcu
`prakse` · `teorija.py` §11

**Tēma:** Vārdnīcas apstaigāšana ar ciklu.
**SR:** Apstaigā vārdnīcu un apstrādā gan atslēgas, gan vērtības.
**Standarts:** T.O.2.4.14. · T.O.2.4.13.

**Gaita**
- 5' — atkārtojums: cikls pa sarakstu
- 10' — demo §11: `for atslega in vardnica`, `.items()`, `.values()`, `.keys()`
- 20' — uzdevumi
- 5' — kā izvadīt vārdnīcu skaisti

**Uzdevumi**
60. Izvadi visas atslēgas un vērtības formātā `Anna: 8`.
61. Aprēķini visu vērtību summu un vidējo.
62. Atrodi atslēgu ar lielāko vērtību.
63. Izvadi tikai tos ierakstus, kuru vērtība ir lielāka par vidējo.
64. ★ Izvadi vārdnīcu, sakārtotu pēc vērtības dilstoši.

**Mājasdarbs:** 62. uzdevums

## 10-058 · Skaitīšana ar vārdnīcu
`prakse` · `teorija.py` §12

**Tēma:** Biežuma skaitīšana ar vārdnīcu.
**SR:** Saskaita elementu biežumu, izmantojot vārdnīcu.
**Standarts:** T.O.2.4.14. · T.O.2.4.16.

**Gaita**
- 5' — kā saskaitīt, cik reižu katrs vārds parādās tekstā?
- 10' — demo §12: skaitīšanas paraugs — pārbaudi, vai atslēga ir, tad palielini
- 20' — uzdevumi
- 5' — kāpēc ar sarakstu tas būtu daudz lēnāk

**Uzdevumi**
65. Saskaiti, cik reižu katrs skaitlis parādās sarakstā.
66. Saskaiti, cik reižu katrs burts parādās vārdā.
67. Atrodi biežāko elementu sarakstā.
68. Programma prasa vārdus un izvada, cik reižu katrs ir ievadīts.
69. ★ Izvadi trīs biežākos elementus dilstošā secībā.

**Mājasdarbs:** 67. uzdevums

## 10-059 · Praktikums: vārdnīcas
`prakse` · FV8 (papīrs)

**Tēma:** Praktikums: vārdnīcu lietošana.
**SR:** Patstāvīgi izvēlas un lieto vārdnīcu datu apstrādes uzdevumā.
**Standarts:** T.O.2.4.14.

**Gaita**
- 15' — **FV8** uz papīra, datori vēl aizvērti
- 5' — uzdevumu nolasīšana
- 20' — patstāvīgs darbs

**Uzdevumi**
70. **Klases žurnāls.** Vārdnīca glabā skolēnu vārdus un atzīmju sarakstus. Programma izvada
   katra vidējo atzīmi un klases vidējo.
71. **Balsošana.** Programma pieņem balsis, līdz ievadīts tukšs teksts, un izvada rezultātus
   dilstošā secībā ar procentiem.
72. ★ **Vārdu biežums.** Programma sadala doto teikumu vārdos un izvada, cik reižu katrs vārds
   parādās, izlaižot vārdus, kas īsāki par trim burtiem.

**Mājasdarbs:** pabeigt 70. uzdevumu

## 10-060 · Saraksts vai vārdnīca?
`jaukta`

**Tēma:** Datu struktūras izvēle uzdevumam.
**SR:** Izvēlas uzdevumam piemērotu datu struktūru un pamato izvēli.
**Standarts:** T.O.2.4.14. · T.Li.2.

**Gaita**
- 10' — seši uzdevumu apraksti; katram jāizlemj: saraksts, vārdnīca vai abi
- 15' — uzdevumi burtnīcā, bez datora
- 10' — pāros salīdzinām izvēles un strīdamies par tām, kur atbildes atšķiras
- 5' — īkšķa likums: ja jāmeklē pēc nosaukuma — vārdnīca; ja svarīga secība — saraksts

**Uzdevumi**
73. Burtnīcā: katram no sešiem uzdevumiem pieraksti izvēlēto struktūru un vienu teikumu
   pamatojuma.
74. Burtnīcā: uzraksti, kā izskatītos dati abos veidos vienam un tam pašam uzdevumam.
75. ★ Atrodi uzdevumu, kuram vajag abus — sarakstu vārdnīcas iekšā vai otrādi — un pieraksti
   tā struktūru.

**Mājasdarbs:** —

## 10-061 · Atkārtojums pirms pārbaudes darba
`jaukta`

**Tēma:** Saraksti un vārdnīcas: atkārtojums. Kods ar roku.
**SR:** Atkārto bloka jēdzienus un vingrinās rakstīt kodu ar roku.
**Standarts:** viss bloks

**Gaita**
- 10' — kopīgi: indeksi, sagriešana, cikls pa vārdnīcu — kur klase kļūdījās visbiežāk
- 20' — **burtnīcā**, bez datora: trīs uzdevumi, kods jāraksta ar roku
- 10' — pārbaudām kopā uz tāfeles

**Uzdevumi**
76. Burtnīcā: uzraksti programmu, kas atrod saraksta vidējo vērtību un saskaita, cik elementu
   ir virs tās.
77. Burtnīcā: uzraksti programmu, kas saskaita burtu biežumu vārdā.
78. Burtnīcā: dots kods ar sagriešanu — pieraksti, ko tas izvadīs.
79. ★ Burtnīcā: uzraksti programmu, kas apvieno divus sakārtotus sarakstus vienā sakārtotā.

**Mājasdarbs:** gatavoties SV4

## 10-062 · Pārbaudes darbs
`pārbaudes darbs`

**Tēma:** Pārbaudes darbs: saraksti, vārdnīcas, datu apstrādes algoritmi.
**SR:** Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā.
**Standarts:** viss bloks

**Gaita**
- 40' — darbs uz papīra, datori aizvērti; kods jāraksta ar roku

**Materiāli:** SV4 — divi varianti, papīra darbs (skat. `kurss/vertesana.md`)

**Mājasdarbs:** —

---

## Metodiskās piezīmes

- **Indeksi sākas ar 0.** Tas skan triviāli, bet `s[len(s)]` kļūda atkārtosies visu bloku.
  Vērts uz tāfeles uzzīmēt sarakstu ar indeksiem virs katra elementa un atstāt to redzamu.
- **Elementu izņemšana ciklā.** 10-046 10. uzdevums ir apzināti lamatas: ja izņem elementus
  no saraksta, pa kuru iet ar ciklu, daļa tiek izlaista. Ļauj klasei uzskriet uz tā un tad
  parādi risinājumu — jaunu sarakstu veidot ir drošāk nekā veco lāpīt.
- **Vārdnīca ir atbilde uz “kā atrast pēc nosaukuma”.** Ja skolēns meklē sarakstā ar ciklu
  pēc vārda, tas ir signāls, ka vajadzēja vārdnīcu. 10-060 par to ir vesela stunda.
- **SV4 ir papīra darbs**, kurā jāraksta kods ar roku ar sarakstiem un vārdnīcām. Tāpēc
  10-060 un 10-061 uzdevumi ir burtnīcā — tā ir vienīgā vieta blokā, kur to var patrenēt.
