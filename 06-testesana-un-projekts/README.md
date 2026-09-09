# 06. Testēšana, atkļūdošana un noslēguma projekts

**22 stundas (10-079 – 10-100)** · Standarta 4. temats “Kā sistemātiski pārbaudīt un
atkļūdot risinājumu?” un 1. temata komplekss sasniedzamais rezultāts

**Bloka mērķis:** atrast un novērst kļūdas savā un citu kodā, izstrādāt testa piemērus un
pabeigt programmu pēc specifikācijas, dokumentējot izstrādes un testēšanas gaitu.

**Teorija un piemēri:** [`teorija.py`](teorija.py) · **Darba fails:** [`uzdevumi.py`](uzdevumi.py)
**Projekts:** [`projekts.md`](projekts.md)
**Noslēgums:** SV6 — projekta demonstrācija un aizstāvēšana (10-099, 10-100)

<!-- TABULA:SAKUMS · pēc izmaiņām: python3 bin/tabula.py 06-testesana-un-projekts/README.md && python3 bin/darbafails.py 06-testesana-un-projekts -->

| Nr. | Tēma | Sasniedzamais rezultāts | Pārbaude |
| --- | --- | --- | --- |
| 10-079 | Kļūdu veidi: sintakses, izpildlaika un loģiskās kļūdas. | Atšķir sintakses, izpildlaika un loģisko kļūdu un nosauc, kad katra parādās. |  |
| 10-080 | Kļūdas paziņojuma uzbūve un lasīšana. | Izlasa kļūdas paziņojumu, atrod kļūdas vietu un izlabo to. |  |
| 10-081 | Atkļūdošanas rīki koda redaktorā. | Lieto pārtraukumpunktus un izpildi pa soļiem, lai atrastu kļūdas vietu. |  |
| 10-082 | Loģiskās kļūdas. Programma strādā, bet dara nepareizi. | Atrod loģisko kļūdu, salīdzinot programmas rezultātu ar sagaidāmo. |  |
| 10-083 | Testa piemēri: ievades un izvades pāri. | Izstrādā testa piemērus dotam uzdevuma aprakstam. |  |
| 10-084 | Robežgadījumi un nederīga ievade. | Nosaka uzdevuma robežgadījumus un pārbauda programmas darbību tajos. |  |
| 10-085 | Testa plāna izveide un testēšanas dokumentēšana. | Izveido testa plānu tabulas veidā un dokumentē testēšanas rezultātus. | **FV11** (papīrs) |
| 10-086 | Citu izstrādāta risinājuma testēšana. Kļūdas ziņojums. | Notestē klasesbiedra programmu un uzraksta korektu kļūdas ziņojumu. |  |
| 10-087 | Noslēguma projekts: specifikācijas izvēle un vērtēšanas kritēriji. | Izvēlas projekta specifikāciju un skaidro, kā tiks vērtēts rezultāts. |  |
| 10-088 | Projekta plānošana: darbu saraksts un blokshēma. | Sadala projektu uzdevumos un pieraksta risinājuma gaitu blokshēmā vai pseidokodā. |  |
| 10-089 | Projekta izstrāde. Datu ievade un pamata funkcijas. | Realizē specifikācijas pamatfunkcionalitāti un saglabā kodu repozitorijā. |  |
| 10-090 | Projekta izstrāde. Datu apstrāde un aprēķini. | Realizē datu apstrādes funkcijas atbilstoši specifikācijai. |  |
| 10-091 | Projekta izstrāde. Datu saglabāšana datnē. | Papildina projektu ar datu saglabāšanu un nolasīšanu no datnes. |  |
| 10-092 | Starpposma demonstrācija un atgriezeniskā saite. | Demonstrē paveikto un sniedz citiem konkrētu, cieņpilnu atgriezenisko saiti. |  |
| 10-093 | Projekta uzlabošana pēc atgriezeniskās saites. | Ievieš uzlabojumus, pamatojoties uz citu sniegto atgriezenisko saiti. |  |
| 10-094 | Projekta testēšana pēc testa plāna. | Izveido un izpilda sava projekta testa plānu, dokumentējot rezultātus. |  |
| 10-095 | Testēšanā atrasto kļūdu novēršana. | Novērš testēšanā atklātās kļūdas un atkārtoti pārbauda rezultātu. |  |
| 10-096 | Projekta dokumentācija: README un lietotāja ceļvedis. | Uzraksta lietotājam saprotamu programmas aprakstu un lietošanas pamācību. |  |
| 10-097 | Koda sakārtošana un pašpārbaude pret specifikāciju. | Salīdzina savu programmu ar specifikāciju un noformē kodu pēc labās prakses principiem. | **FV12** (dators) |
| 10-098 | Projekta prezentācijas sagatavošana. | Sagatavo īsu demonstrāciju, kas parāda problēmu, risinājumu un izstrādes gaitu. |  |
| 10-099 | Noslēguma projekta demonstrācija un aizstāvēšana. | Demonstrē izstrādāto risinājumu un pamato izstrādes laikā pieņemtos lēmumus. | **SV6** |
| 10-100 | Noslēguma projekta demonstrācija un aizstāvēšana. Kursa noslēgums. | Demonstrē risinājumu; reflektē par gada laikā apgūto. | **SV6** |

<!-- TABULA:BEIGAS -->

---

## 10-079 · Kļūdu veidi
`teorija` · `teorija.py` §1

**Tēma:** Kļūdu veidi: sintakses, izpildlaika un loģiskās kļūdas.
**SR:** Atšķir sintakses, izpildlaika un loģisko kļūdu un nosauc, kad katra parādās.
**Standarts:** T.Li.2.

**Gaita**
- 10' — trīs programmas, trīs dažādas problēmas: kura vispār nepalaižas, kura avarē, kura
  strādā nepareizi
- 15' — demo §1: kad kļūdu pamana interpretators un kad to pamana tikai cilvēks
- 10' — klase klasificē 8 dotos piemērus
- 5' — kura kļūda ir visbīstamākā un kāpēc

**Uzdevumi**
1. Astoņiem dotajiem koda fragmentiem nosaki kļūdas veidu.
2. Katram veidam uzraksti savu piemēru.
3. ★ Uzraksti programmu, kurā ir loģiskā kļūda, kas parādās tikai ar noteiktu ievadi.

**Mājasdarbs:** 2. uzdevums

## 10-080 · Kļūdas paziņojuma lasīšana
`prakse` · `teorija.py` §2

**Tēma:** Kļūdas paziņojuma uzbūve un lasīšana.
**SR:** Izlasa kļūdas paziņojumu, atrod kļūdas vietu un izlabo to.
**Standarts:** T.O.2.4.10. · T.V.1.3.2.

**Gaita**
- 5' — kļūdas paziņojums nav sods, bet norāde
- 10' — demo §2: pēdējā rinda saka **ko**, rindas virs tās saka **kur**
- 20' — uzdevumi
- 5' — biežākie kļūdu tipi un ko tie parasti nozīmē

**Uzdevumi**
4. Piecām kļūdainām programmām nolasi paziņojumu un pieraksti rindas numuru un kļūdas tipu.
5. Izlabo visas piecas.
6. Uzraksti, ko nozīmē `NameError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`.
7. ★ Izraisi katru no piecām kļūdām ar nolūku un pieraksti, ar kādu kodu tas izdevās.

**Mājasdarbs:** 6. uzdevums

## 10-081 · Atkļūdošanas rīki
`prakse` · `teorija.py` §3

**Tēma:** Atkļūdošanas rīki koda redaktorā.
**SR:** Lieto pārtraukumpunktus un izpildi pa soļiem, lai atrastu kļūdas vietu.
**Standarts:** T.O.2.3.2. · T.V.1.3.2.

**Gaita**
- 5' — kā uzzināt, kāda vērtība mainīgajam ir konkrētā brīdī
- 15' — demo: pārtraukumpunkts, izpilde pa soļiem, mainīgo vērtību skats
- 15' — uzdevumi
- 5' — kad `print` ir ātrāks par atkļūdotāju

**Uzdevumi**
8. Uzliec pārtraukumpunktu dotajā programmā un izpildi to pa soļiem. Pieraksti mainīgo
   vērtības katrā solī.
9. Atrodi ar atkļūdotāju kļūdu programmā, kurā cikls izpildās par vienu reizi par daudz.
10. Salīdzini: to pašu kļūdu atrodi ar `print` izsaukumiem. Kurš veids bija ātrāks?
11. ★ Programmā ar ligzdotiem cikliem atrodi, kurā solī vērtība kļūst nepareiza.

**Mājasdarbs:** 10. uzdevums

## 10-082 · Loģisko kļūdu meklēšana
`prakse` · `teorija.py` §4

**Tēma:** Loģiskās kļūdas. Programma strādā, bet dara nepareizi.
**SR:** Atrod loģisko kļūdu, salīdzinot programmas rezultātu ar sagaidāmo.
**Standarts:** T.V.1.3.2. · T.Li.2.

**Gaita**
- 5' — programma nav avarējusi, bet atbilde ir nepareiza. Kur sākt?
- 10' — demo §4: sadali programmu pa daļām un pārbaudi katru atsevišķi
- 20' — uzdevumi
- 5' — kāpēc loģiskās kļūdas ir bīstamākās

**Uzdevumi**
12. Dotā programma aprēķina vidējo atzīmi nepareizi. Atrodi, kur.
13. Dotā programma nekad neizvada `Karsts`. Kāpēc?
14. Dotā programma saskaita par vienu elementu par daudz. Kāpēc?
15. ★ Dotā programma strādā pareizi ar pozitīviem skaitļiem, bet nepareizi ar negatīviem.
   Atrodi cēloni.

**Mājasdarbs:** 14. uzdevums

## 10-083 · Testa piemēri
`jaukta` · `teorija.py` §5

**Tēma:** Testa piemēri: ievades un izvades pāri.
**SR:** Izstrādā testa piemērus dotam uzdevuma aprakstam.
**Standarts:** T.V.1.3.2. · T.O.2.4.6.

**Gaita**
- 10' — kāpēc nevar notestēt ar visām iespējamām ievadēm
- 10' — trīs testu veidi: pareiza ievade, nepareiza ievade, robežgadījums
- 15' — uzdevumi burtnīcā
- 5' — cik testu ir pietiekami?

**Uzdevumi**
16. Burtnīcā: funkcijai `biletes_cena(vecums)` izstrādā 6 testa piemērus tabulas veidā —
   ievade, sagaidāmā izvade, kāpēc šis tests vajadzīgs.
17. Burtnīcā: tas pats funkcijai, kas pārbauda paroles garumu.
18. Datorā: izpildi savus testus ar reālu funkciju un pieraksti rezultātus.
19. ★ Atrodi testa piemēru, kas dotajā funkcijā atklāj kļūdu, kuru pārējie testi nepamana.

**Mājasdarbs:** 18. uzdevums

## 10-084 · Robežgadījumi
`prakse` · `teorija.py` §6

**Tēma:** Robežgadījumi un nederīga ievade.
**SR:** Nosaka uzdevuma robežgadījumus un pārbauda programmas darbību tajos.
**Standarts:** T.V.1.3.2. · T.O.2.4.6.

**Gaita**
- 5' — “no 7 līdz 18 gadiem” — vai 7 un 18 ietilpst?
- 10' — demo §6: robeža, tukša ievade, nulle, negatīva vērtība, pārāk garš teksts
- 20' — uzdevumi
- 5' — kur robežgadījumi sastopami ikdienā (paroles, vecums, datumi)

**Uzdevumi**
20. Dotajai funkcijai uzskaiti visus robežgadījumus un pārbaudi katru.
21. Atrodi trīs dotajās programmās kļūdu, kas parādās tikai robežvērtībā.
22. Papildini savu 10-033 kalkulatoru ar dalīšanu ar nulli un pārbaudi to.
23. ★ Uzraksti funkciju, kas pārbauda datumu, un notestē to ar 29. februāri.

**Mājasdarbs:** 22. uzdevums

## 10-085 · Testa plāns
`jaukta` · FV11 (papīrs)

**Tēma:** Testa plāna izveide un testēšanas dokumentēšana.
**SR:** Izveido testa plānu tabulas veidā un dokumentē testēšanas rezultātus.
**Standarts:** T.V.1.3.2. · T.O.2.4.6.

**Gaita**
- 15' — **FV11** uz papīra, datori vēl aizvērti
- 10' — testa plāna tabula: numurs, ievade, sagaidāmais, faktiskais, rezultāts
- 15' — uzdevumi

**Uzdevumi**
24. Izveido testa plānu savai 10-033 kalkulatora programmai (vismaz 8 testi).
25. Izpildi plānu un aizpildi faktisko rezultātu kolonnu.
26. Pieraksti secinājumus: kas neizdevās un ko ar to darīsi.
27. ★ Pievieno testa plānam vismaz divus testus, kas pārbauda nederīgu ievadi.

**Mājasdarbs:** pabeigt testa plānu

## 10-086 · Svešas programmas testēšana
`prakse`

**Tēma:** Citu izstrādāta risinājuma testēšana. Kļūdas ziņojums.
**SR:** Notestē klasesbiedra programmu un uzraksta korektu kļūdas ziņojumu.
**Standarts:** T.V.1.3.2. · Ieradumi

**Gaita**
- 10' — labs kļūdas ziņojums: ko darīju, ko sagaidīju, kas notika
- 20' — apmaināmies programmām un testējam
- 10' — saņemam ziņojumus par savu programmu un labojam vismaz vienu

**Uzdevumi**
28. Notestē klasesbiedra programmu pēc sava testa plāna.
29. Uzraksti vismaz divus kļūdas ziņojumus pēc parauga: darbība, sagaidāmais, faktiskais.
30. Izlabo vismaz vienu kļūdu, ko atrada tavā programmā.
31. ★ Uzraksti ziņojumu par lietojamības problēmu, kas nav kļūda — kaut ko, kas strādā, bet
   ir neērti.

**Mājasdarbs:** izlabot atrastās kļūdas

## 10-087 · Projekta izvēle
`teorija` · [`projekts.md`](projekts.md)

**Tēma:** Noslēguma projekts: specifikācijas izvēle un vērtēšanas kritēriji.
**SR:** Izvēlas projekta specifikāciju un skaidro, kā tiks vērtēts rezultāts.
**Standarts:** T.O.2.4.5. · T.O.2.4.1.

**Gaita**
- 15' — iepazīstamies ar trim specifikācijām `projekts.md`
- 10' — pārrunājam vērtēšanas kritērijus un termiņus
- 10' — katrs izvēlas un pieraksta izvēli ar pamatojumu
- 5' — repozitorija izveide projektam

**Mājasdarbs:** izveidot repozitoriju un ielikt tajā izvēlēto specifikāciju

## 10-088 · Projekta plānošana
`jaukta`

**Tēma:** Projekta plānošana: darbu saraksts un blokshēma.
**SR:** Sadala projektu uzdevumos un pieraksta risinājuma gaitu blokshēmā vai pseidokodā.
**Standarts:** T.O.2.4.1. · T.O.2.4.3.

**Gaita**
- 10' — no specifikācijas uz funkciju sarakstu (atkārtojam 10-040)
- 15' — burtnīcā: blokshēma vai pseidokods galvenajai daļai
- 10' — darbu saraksts ar termiņiem sešām izstrādes stundām
- 5' — plāns iet repozitorijā kā `PLANS.md`

**Mājasdarbs:** pabeigt `PLANS.md`

## 10-089 · Projekts: izstrāde
`prakse`

**Tēma:** Projekta izstrāde. Datu ievade un pamata funkcijas.
**SR:** Realizē specifikācijas pamatfunkcionalitāti un saglabā kodu repozitorijā.
**Standarts:** T.O.2.4.5. · T.O.2.4.9.

**Gaita**
- 35' — izstrāde, individuālas konsultācijas
- 5' — commit ar jēgpilnu aprakstu

**Stundas beigās:** repozitorijā ir programma, kas nolasa ievadi un veic vienu no
specifikācijā prasītajām darbībām.

**Mājasdarbs:** commit ar paveikto

## 10-090 · Projekts: izstrāde
`prakse`

**Tēma:** Projekta izstrāde. Datu apstrāde un aprēķini.
**SR:** Realizē datu apstrādes funkcijas atbilstoši specifikācijai.
**Standarts:** T.O.2.4.5. · T.O.2.4.13.

**Gaita**
- 35' — izstrāde
- 5' — commit

**Stundas beigās:** darbojas vismaz divas specifikācijā prasītās funkcijas.

**Mājasdarbs:** commit ar paveikto

## 10-091 · Projekts: izstrāde
`prakse`

**Tēma:** Projekta izstrāde. Datu saglabāšana datnē.
**SR:** Papildina projektu ar datu saglabāšanu un nolasīšanu no datnes.
**Standarts:** T.O.2.4.14. · T.O.2.4.5.

**Gaita**
- 35' — izstrāde
- 5' — commit

**Stundas beigās:** programma saglabā datus datnē un spēj tos nolasīt atpakaļ.

**Mājasdarbs:** commit ar paveikto

## 10-092 · Starpposma demonstrācija
`jaukta`

**Tēma:** Starpposma demonstrācija un atgriezeniskā saite.
**SR:** Demonstrē paveikto un sniedz citiem konkrētu, cieņpilnu atgriezenisko saiti.
**Standarts:** T.V.1.3.2. · Ieradumi

**Gaita**
- 20' — katrs 2 minūtēs parāda, kas strādā un kas vēl nē
- 15' — atgriezeniskā saite pēc parauga: kas strādā labi, kas nav skaidrs, ko ieteiktu
- 5' — katrs pieraksta trīs lietas, ko labos

**Mājasdarbs:** pieraksts `PLANS.md` par to, kas mainīsies

## 10-093 · Projekts: uzlabojumi
`prakse`

**Tēma:** Projekta uzlabošana pēc atgriezeniskās saites.
**SR:** Ievieš uzlabojumus, pamatojoties uz citu sniegto atgriezenisko saiti.
**Standarts:** T.V.1.3.2. · T.O.2.4.5.

**Gaita**
- 35' — izstrāde
- 5' — commit

**Stundas beigās:** ieviesti vismaz divi uzlabojumi, kas pierakstīti `PLANS.md`.

**Mājasdarbs:** commit ar paveikto

## 10-094 · Projekts: testēšana
`prakse`

**Tēma:** Projekta testēšana pēc testa plāna.
**SR:** Izveido un izpilda sava projekta testa plānu, dokumentējot rezultātus.
**Standarts:** T.V.1.3.2. · T.O.2.4.6.

**Gaita**
- 10' — testa plāna izveide savam projektam (vismaz 10 testi)
- 25' — testu izpilde un rezultātu pierakstīšana
- 5' — `TESTI.md` iet repozitorijā

**Mājasdarbs:** pabeigt `TESTI.md`

## 10-095 · Projekts: kļūdu labošana
`prakse`

**Tēma:** Testēšanā atrasto kļūdu novēršana.
**SR:** Novērš testēšanā atklātās kļūdas un atkārtoti pārbauda rezultātu.
**Standarts:** T.V.1.3.2.

**Gaita**
- 35' — kļūdu labošana; pēc katras izlabotās kļūdas tests jāizpilda vēlreiz
- 5' — `TESTI.md` atjaunināšana

**Stundas beigās:** visi testi, kas bija sarkani, ir izpildīti vēlreiz.

**Mājasdarbs:** commit ar paveikto

## 10-096 · Projekts: dokumentācija
`jaukta`

**Tēma:** Projekta dokumentācija: README un lietotāja ceļvedis.
**SR:** Uzraksta lietotājam saprotamu programmas aprakstu un lietošanas pamācību.
**Standarts:** T.O.2.4.7. · T.V.2.3.10.

**Gaita**
- 10' — ko lietotājs grib zināt: kas tā ir, kā palaist, ko var darīt
- 25' — `README.md` rakstīšana
- 5' — apmaināmies un pārbaudām: vai pēc svešas pamācības var programmu palaist

**Mājasdarbs:** pabeigt `README.md`

## 10-097 · Projekts: pašpārbaude
`prakse` · FV12 (dators)

**Tēma:** Koda sakārtošana un pašpārbaude pret specifikāciju.
**SR:** Salīdzina savu programmu ar specifikāciju un noformē kodu pēc labās prakses principiem.
**Standarts:** T.V.1.1.1. · T.O.2.4.8.

**Gaita**
- 15' — **FV12** pie datora: pašpārbaudes tabula pret specifikāciju
- 20' — koda sakārtošana: nosaukumi, komentāri, atkāpes, liekā koda izmešana
- 5' — commit

**Mājasdarbs:** pabeigt sakārtošanu

## 10-098 · Prezentācijas sagatavošana
`jaukta`

**Tēma:** Projekta prezentācijas sagatavošana.
**SR:** Sagatavo īsu demonstrāciju, kas parāda problēmu, risinājumu un izstrādes gaitu.
**Standarts:** T.O.2.4.7. · T.V.2.3.10.

**Gaita**
- 10' — kas jāpaspēj 5 minūtēs: problēma, demonstrācija, grūtākā vieta, ko iemācījos
- 20' — sagatavošanās, ģenerālmēģinājums pāros
- 10' — divi brīvprātīgie izmēģina visas klases priekšā

**Mājasdarbs:** gatavoties aizstāvēšanai

## 10-099 · SV6: aizstāvēšana
`pārbaudes darbs`

**Tēma:** Noslēguma projekta demonstrācija un aizstāvēšana.
**SR:** Demonstrē izstrādāto risinājumu un pamato izstrādes laikā pieņemtos lēmumus.
**Standarts:** viss bloks, komplekss sasniedzamais rezultāts

**Gaita**
- 40' — aizstāvēšanās pēc grafika, 5 min katram: demonstrācija un jautājumi par savu kodu

**Materiāli:** vērtēšanas rubrika un jautājumu kopums — `sv-fv` repozitorijā

**Mājasdarbs:** —

## 10-100 · SV6: aizstāvēšana
`pārbaudes darbs`

**Tēma:** Noslēguma projekta demonstrācija un aizstāvēšana. Kursa noslēgums.
**SR:** Demonstrē risinājumu; reflektē par gada laikā apgūto.
**Standarts:** viss bloks

**Gaita**
- 30' — atlikušās aizstāvēšanās
- 10' — kopīga refleksija: kas šogad bija grūtākais, ko darīsim 11. klasē

**Mājasdarbs:** —

---

## Metodiskās piezīmes

- **Testēšana pirms projekta, nevis pēc.** 10-079…10-086 dod rīkus, kas projektā tiek
  lietoti katru stundu. Ja testēšanu māca pēc projekta, tā paliek teorija.
- **Katrai izstrādes stundai ir “stundas beigās”.** Tas nav formalitāte: projekta stundas
  bez konkrēta mērķa pārvēršas par 40 minūtēm, kurās kods nekustas. Ja skolēns mērķi
  nesasniedz, tas ir signāls konsultācijai, nevis vērtējumam.
- **Aizstāvēšana ir svarīgākā daļa.** Projektu var uzrakstīt kāds cits vai kaut kas cits.
  Skolēns, kurš nespēj paskaidrot savu kodu un tajā uz vietas veikt nelielu izmaiņu, nav
  izpildījis kompleksu sasniedzamo rezultātu, lai cik laba būtu programma.
- **Commit vēsture ir daļa no darba.** Projekts, kas parādās vienā komitā pēdējā vakarā,
  ir pats par sevi informācija. Tāpēc katras izstrādes stundas beigās ir commit.
