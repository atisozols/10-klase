# 03. Funkcijas, koda stils un specifikācija

**16 stundas (10-029 – 10-044)** · Standarta 1. temats, komplekss sasniedzamais rezultāts

**Bloka mērķis:** sadalīt uzdevumu funkcijās un uzrakstīt programmu, kas atbilst dotai
programmatūras prasību specifikācijai, glabājot kodu versiju vadības sistēmā.

**Teorija un piemēri:** [`teorija.py`](teorija.py) · **Darba fails:** [`uzdevumi.py`](uzdevumi.py)
**Pārbaudes darbi:** privātajā `sv-fv` repozitorijā
**Noslēgums:** SV3 — programma pēc specifikācijas, dators, 80 min (10-043, 10-044)

<!-- TABULA:SAKUMS · pēc izmaiņām: python3 bin/tabula.py 03-funkcijas/README.md && python3 bin/darbafails.py 03-funkcijas -->

| Nr. | Tēma | Sasniedzamais rezultāts | Pārbaude |
| --- | --- | --- | --- |
| 10-029 | Funkcijas jēdziens. Funkcijas definēšana un izsaukšana. | Definē funkciju bez parametriem un izsauc to programmā. |  |
| 10-030 | Funkcijas parametri un argumenti. | Definē funkciju ar parametriem un padod tai vērtības izsaukuma brīdī. |  |
| 10-031 | Atgriežamā vērtība. Atšķirība starp `return` un `print`. | Uzraksta funkciju, kas atgriež vērtību, un izmanto to aprēķinos. |  |
| 10-032 | Vairāki parametri. Noklusējuma vērtības. | Lieto noklusējuma parametru vērtības un pamato, kad tās ir noderīgas. |  |
| 10-033 | Praktikums: funkciju izstrāde un lietošana. | Patstāvīgi sadala uzdevumu funkcijās un realizē tās. | **FV5** (dators) |
| 10-034 | Kompleksa uzdevuma sadalīšana mazākos posmos. | Sadala doto uzdevumu funkcijās un pamato sadalījumu. |  |
| 10-035 | Lokāli un globāli mainīgie. | Skaidro, kur mainīgais ir pieejams, un izvairās no globālu mainīgo lietošanas funkcijās. |  |
| 10-036 | Iebūvētās funkcijas. Programmēšanas valodas dokumentācijas lietošana. | Atrod dokumentācijā vajadzīgo funkciju un izmanto to savā programmā. |  |
| 10-037 | Koda pieraksta stils. Komentāri un funkcijas apraksts. | Noformē kodu atbilstoši labās prakses principiem un apraksta funkciju ar komentāru. |  |
| 10-038 | Versiju vadība komandrindā. Atvērtā koda licences. | Saglabā un iesūta izmaiņas komandrindā; izvēlas savam projektam licenci un pamato izvēli. |  |
| 10-039 | Programmatūras prasību specifikācija: kas tā ir un kāpēc vajadzīga. | Skaidro, kas ir programmatūras prasību specifikācija un kāda informācija tajā ir. |  |
| 10-040 | Specifikācijas lasīšana. Prasību pārvēršana funkciju sarakstā. | Izlasa specifikāciju un pieraksta, kādas funkcijas nepieciešamas tās izpildei. | **FV6** (papīrs) |
| 10-041 | Programmas izstrāde pēc dotas specifikācijas. | Realizē specifikācijā aprakstīto funkcionalitāti un saglabā kodu repozitorijā. |  |
| 10-042 | Programmas pabeigšana un pārbaude pret specifikāciju. | Salīdzina savu programmu ar specifikāciju un novērš neatbilstības. |  |
| 10-043 | Pārbaudes darbs: programma pēc specifikācijas. | Patstāvīgi izstrādā programmu, kas atbilst dotai specifikācijai. | **SV3** |
| 10-044 | Pārbaudes darbs: programma pēc specifikācijas. Pašpārbaude. | Pabeidz programmu un pārbauda tās atbilstību specifikācijai. | **SV3** |

<!-- TABULA:BEIGAS -->

---

## 10-029 · Kāpēc vajadzīgas funkcijas
`prakse` · `teorija.py` §1

**Tēma:** Funkcijas jēdziens. Funkcijas definēšana un izsaukšana.
**SR:** Definē funkciju bez parametriem un izsauc to programmā.
**Standarts:** T.O.2.4.13. · T.Li.2.

**Gaita**
- 5' — parādām 40 rindu programmu, kurā viens un tas pats fragments atkārtojas trīsreiz
- 10' — demo §1: `def`, izsaukums, kāpēc definīcijai jābūt pirms izsaukuma
- 20' — uzdevumi
- 5' — kas notiek, ja funkciju definē, bet neizsauc

**Uzdevumi**
1. Uzraksti funkciju `sasveicinies()`, kas izvada `Sveiks!`, un izsauc to trīs reizes.
2. Uzraksti funkciju `atdalitajs()`, kas izvada 30 domuzīmes vienā rindā. Izmanto to starp
   dažādām programmas daļām.
3. Uzraksti funkciju `izvadi_izvelni()`, kas izvada trīs izvēlnes punktus.
4. Paņem savu 10-018 krājkonta programmu un ieliec aprēķina daļu funkcijā.
5. ★ Uzraksti funkciju, kas izvada šodienas datumu, izmantojot moduli `datetime`. Atrodi
   dokumentācijā, kā to izdarīt.

**Mājasdarbs:** 3. uzdevums

## 10-030 · Parametri
`prakse` · `teorija.py` §2

**Tēma:** Funkcijas parametri un argumenti.
**SR:** Definē funkciju ar parametriem un padod tai vērtības izsaukuma brīdī.
**Standarts:** T.O.2.4.13. · T.O.2.4.8.

**Gaita**
- 5' — atkārtojums: funkcija bez parametriem vienmēr dara vienu un to pašu
- 10' — demo §2: parametrs kā mainīgais, kas dabū vērtību no izsaukuma
- 20' — uzdevumi
- 5' — kāda atšķirība starp parametru un argumentu

**Uzdevumi**
6. Uzraksti funkciju `sasveicinies(vards)`, kas izvada `Sveiks, Anna!`.
7. Uzraksti funkciju `atdalitajs(simbols, garums)`, kas izvada norādīto simbolu norādīto
   reižu skaitu.
8. Uzraksti funkciju `izvadi_cenu(prece, cena)`, kas izvada `Piens — 1.09 EUR`.
9. Uzraksti funkciju `taisnsturis(augstums, platums)`, kas izvada taisnstūri no zvaigznītēm.
10. ★ Uzraksti funkciju `atkartot(teksts, reizes)`, kas izvada tekstu tik reižu, bet katrā
   rindā ar vienu atstarpi vairāk nekā iepriekšējā.

**Mājasdarbs:** 8. uzdevums

## 10-031 · return un print nav viens un tas pats
`prakse` · `teorija.py` §3

**Tēma:** Atgriežamā vērtība. Atšķirība starp `return` un `print`.
**SR:** Uzraksta funkciju, kas atgriež vērtību, un izmanto to aprēķinos.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — kāpēc `x = izvada_summu(2, 3)` dod `None`
- 15' — demo §3: `return` beidz funkciju; atgriezto vērtību var glabāt un lietot tālāk
- 15' — uzdevumi
- 5' — kad funkcijai jāizvada un kad jāatgriež

**Uzdevumi**
11. Uzraksti funkciju `summa(a, b)`, kas **atgriež** summu. Izvadi rezultātu ar `print`.
12. Uzraksti funkciju `kvadrats(n)` un izmanto to, lai aprēķinātu `kvadrats(3) + kvadrats(4)`.
13. Uzraksti funkciju `ir_para(n)`, kas atgriež `True` vai `False`, un izmanto to `if` iekšā.
14. Uzraksti funkciju `celsija_uz_farenheitu(c)` un ar ciklu izvadi tabulu no −10 līdz 40.
15. Kas notiek pēc `return`? Uzraksti funkciju, kurā pēc `return` ir vēl viens `print`, un
   pārbaudi.
16. ★ Uzraksti funkciju `lielakais(a, b, c)`, kas atgriež lielāko no trim skaitļiem,
   neizmantojot `max()`.

**Mājasdarbs:** 13. uzdevums

## 10-032 · Vairāki parametri un noklusējuma vērtības
`prakse` · `teorija.py` §4

**Tēma:** Vairāki parametri. Noklusējuma vērtības.
**SR:** Lieto noklusējuma parametru vērtības un pamato, kad tās ir noderīgas.
**Standarts:** T.O.2.4.13. · T.O.2.4.10.

**Gaita**
- 5' — funkcija, kuru gandrīz vienmēr sauc ar vienu un to pašu vērtību
- 10' — demo §4: noklusējuma vērtība; kāpēc tā jāliek pēdējā
- 20' — uzdevumi
- 5' — parametru secība un tās nozīme

**Uzdevumi**
17. Uzraksti `sasveicinies(vards, sveiciens="Sveiks")` un izsauc to abos veidos.
18. Uzraksti `cena_ar_pvn(cena, likme=0.21)`, kas atgriež cenu ar PVN.
19. Uzraksti `atkartot(teksts, reizes=3)`.
20. Uzraksti `noapalot(skaitlis, cipari=2)`, kas atgriež noapaļotu vērtību.
21. ★ Uzraksti `izvadi_tabulu(dati, platums=10)`, kas izvada vērtības izlīdzinātās kolonnās.

**Mājasdarbs:** 18. uzdevums

## 10-033 · Praktikums: funkciju rakstīšana
`prakse` · FV5 (dators)

**Tēma:** Praktikums: funkciju izstrāde un lietošana.
**SR:** Patstāvīgi sadala uzdevumu funkcijās un realizē tās.
**Standarts:** T.O.2.4.13. · T.O.2.4.8.

**Gaita**
- 5' — uzdevumu nolasīšana
- 20' — patstāvīgs darbs
- 15' — **FV5** pie datora

**Uzdevumi**
22. **Kalkulators.** Uzraksti četras funkcijas (saskaitīt, atņemt, reizināt, dalīt), katra
   atgriež rezultātu. Programma prasa divus skaitļus un darbību un izvada atbildi.
   Dalīšanā ar nulli izvada paziņojumu, nevis avarē.
23. **Ģeometrija.** Uzraksti funkcijas `riņķa_laukums(r)`, `taisnstura_laukums(a, b)` un
   `trijstura_laukums(a, h)`. Programma prasa figūru un tās izmērus.
24. ★ **Vienību pārveidotājs.** Uzraksti funkcijas pārveidošanai starp km/jūdzēm, kg/mārciņām
   un °C/°F. Programma piedāvā izvēlni.

**Mājasdarbs:** pabeigt 22. uzdevumu

## 10-034 · Uzdevuma sadalīšana funkcijās
`jaukta` · `teorija.py` §5

**Tēma:** Kompleksa uzdevuma sadalīšana mazākos posmos.
**SR:** Sadala doto uzdevumu funkcijās un pamato sadalījumu.
**Standarts:** T.O.2.4.1. · T.Li.2.

**Gaita**
- 10' — dota 60 rindu programma vienā gabalā; kur to sagriezt?
- 10' — demo §5: viena funkcija — viens darbs; nosaukums kā darbības vārds
- 15' — uzdevumi (pirmie divi burtnīcā, bez datora)
- 5' — kā saprast, ka funkcija ir par lielu

**Uzdevumi**
25. Burtnīcā: dota uzdevuma apraksts par bibliotēkas grāmatu uzskaiti. Pieraksti, kādas
   funkcijas tev būtu vajadzīgas, un katrai — nosaukumu un parametrus. Kodu nerakstīt.
26. Burtnīcā: tas pats skolas ēdnīcas pasūtījumu sistēmai.
27. Datorā: realizē trīs no savām 25. uzdevuma funkcijām.
28. ★ Paņem savu garāko līdzšinējo programmu un pārraksti to tā, lai galvenā daļa būtu
   ne garāka par 15 rindām un pārējais būtu funkcijās.

**Mājasdarbs:** 27. uzdevums

## 10-035 · Mainīgā darbības apgabals
`prakse` · `teorija.py` §6

**Tēma:** Lokāli un globāli mainīgie.
**SR:** Skaidro, kur mainīgais ir pieejams, un izvairās no globālu mainīgo lietošanas funkcijās.
**Standarts:** T.O.2.4.13. · T.Li.2.

**Gaita**
- 5' — kāpēc funkcijā izveidots mainīgais ārpus tās nav pieejams
- 10' — demo §6: lokāls, globāls, un kāpēc funkcijai labāk padot vērtību, nevis to “paņemt”
- 20' — uzdevumi
- 5' — biežākā kļūda: funkcija strādā tikai ar konkrētu mainīgo nosaukumu

**Uzdevumi**
29. Nepalaižot kodu, pieraksti, ko izvadīs katrs no trim dotajiem fragmentiem (uz tāfeles).
30. Dota funkcija, kas izmanto globālu mainīgo. Pārraksti to tā, lai vērtību saņem kā parametru.
31. Uzraksti funkciju `skaitit(saraksts, vertiba)`, kas neizmanto neko no ārpuses.
32. ★ Uzraksti divas funkcijas, kurās ir vienāds lokālā mainīgā nosaukums, un parādi, ka tās
   viena otru netraucē.

**Mājasdarbs:** 30. uzdevums

## 10-036 · Iebūvētās funkcijas un dokumentācija
`prakse` · `teorija.py` §7

**Tēma:** Iebūvētās funkcijas. Programmēšanas valodas dokumentācijas lietošana.
**SR:** Atrod dokumentācijā vajadzīgo funkciju un izmanto to savā programmā.
**Standarts:** T.O.2.4.10. · T.O.2.3.2.

**Gaita**
- 5' — cik daudz jau ir uzrakstīts tavā vietā
- 10' — demo §7: `len`, `max`, `min`, `sum`, `abs`, `round`; kā lasīt dokumentācijas ierakstu
- 20' — uzdevumi, katram jāatrod risinājums dokumentācijā
- 5' — kā uzdot jautājumu dokumentācijai, nevis čatam

**Uzdevumi**
33. Atrodi dokumentācijā, ko dara `round()` ar otro parametru, un uzraksti piemēru.
34. Atrodi, kā `abs()` darbojas ar decimāldaļām.
35. Izmanto `min()` un `max()` savā 10-025 uzdevumā un salīdzini ar savu ciklu.
36. Atrodi moduli `random` un uzraksti programmu, kas izvada nejaušu skaitli no 1 līdz 6.
37. ★ Atrodi funkciju, kas noapaļo uz augšu (nevis uz tuvāko), un pieraksti, kurā modulī tā ir.

**Mājasdarbs:** 36. uzdevums

## 10-037 · Koda stils un komentāri
`jaukta` · `teorija.py` §8

**Tēma:** Koda pieraksta stils. Komentāri un funkcijas apraksts.
**SR:** Noformē kodu atbilstoši labās prakses principiem un apraksta funkciju ar komentāru.
**Standarts:** T.O.2.4.8. · T.Li.2.

**Gaita**
- 10' — atkārtojam sešus principus; kāpēc tie ir vērtēšanas kritērijs, ne gaumes jautājums
- 10' — demo §8: funkcijas apraksts (docstring), labs un slikts komentārs
- 15' — uzdevumi, pirmie divi burtnīcā
- 5' — savstarpēja koda apmaiņa un viens ieteikums katram

**Uzdevumi**
38. Burtnīcā: pārraksti doto funkciju ar jēgpilniem nosaukumiem.
39. Burtnīcā: katrai no trim funkcijām uzraksti vienas rindas aprakstu.
40. Datorā: paņem savu 10-033 kalkulatoru un noformē to pēc visiem sešiem principiem.
41. ★ Atrodi savā vecajā kodā komentāru, kas tikai atkārto to, ko kods jau pasaka, un
   pārraksti to par komentāru, kas skaidro **kāpēc**.

**Mājasdarbs:** 40. uzdevums

## 10-038 · Git komandrindā un licences
`prakse`

**Tēma:** Versiju vadība komandrindā. Atvērtā koda licences.
**SR:** Saglabā un iesūta izmaiņas komandrindā; izvēlas savam projektam licenci un pamato izvēli.
**Standarts:** T.O.2.4.9. · T.Li.2.

**Gaita**
- 10' — `git status`, `git add`, `git commit -m`, `git push`: ko katra komanda dara
- 10' — kas ir licence un ko tā atļauj; MIT, GPL, Apache
- 15' — uzdevumi
- 5' — labs commit apraksts: ko tu darīji, nevis “update”

**Uzdevumi**
42. Izpildi pilnu ciklu komandrindā: izmaini failu, `git status`, `git add`, `git commit`,
   `git push`. Pārbaudi rezultātu GitHub.
43. Apskati savu repozitorija vēsturi ar `git log --oneline`. Cik commit tev ir?
44. Salīdzini MIT un GPL licences un pieraksti `README.md`, kuru izvēlējies savam
   repozitorijam un kāpēc.
45. Pārraksti trīs savus vecos commit aprakstus tā, kā tie būtu jāraksta (tikai tekstā,
   vēsturi nemainām).
46. ★ Uzzini, ko dara `git diff`, un parādi ar to savu pēdējo izmaiņu.

**Mājasdarbs:** 44. uzdevums

## 10-039 · Programmatūras prasību specifikācija
`teorija`

**Tēma:** Programmatūras prasību specifikācija: kas tā ir un kāpēc vajadzīga.
**SR:** Skaidro, kas ir programmatūras prasību specifikācija un kāda informācija tajā ir.
**Standarts:** T.Li.2. · T.V.1.1.1.

**Gaita**
- 10' — pasūtītājs saka “uztaisi man kalkulatoru”. Kas var noiet greizi?
- 10' — specifikācijas daļas: mērķis, funkcionālās prasības, ievade/izvade, pieņemšanas kritēriji
- 15' — salīdzinām divas specifikācijas: viena labi, otra slikti uzrakstīta; kur tieši trūkst informācijas
- 5' — kāpēc specifikācija ir arī izstrādātāja aizsardzība

**Mājasdarbs:** —

## 10-040 · No specifikācijas uz funkcijām
`jaukta` · FV6 (papīrs)

**Tēma:** Specifikācijas lasīšana. Prasību pārvēršana funkciju sarakstā.
**SR:** Izlasa specifikāciju un pieraksta, kādas funkcijas nepieciešamas tās izpildei.
**Standarts:** T.V.1.1.1. · T.O.2.4.1.

**Gaita**
- 15' — **FV6** uz papīra, datori vēl aizvērti
- 15' — kopīgi: dota specifikācija, izrakstām no tās funkciju sarakstu ar parametriem
- 10' — pāros: otra specifikācija, tas pats patstāvīgi

**Uzdevumi**
47. Burtnīcā: dotajai specifikācijai pieraksti funkciju sarakstu — nosaukums, parametri,
   ko atgriež. Kodu nerakstīt.
48. Burtnīcā: atzīmē specifikācijā vietas, kas ir neskaidras vai pretrunīgas, un pieraksti,
   ko tu jautātu pasūtītājam.
49. ★ Uzraksti specifikācijai vienu papildu prasību, kas tev šķiet trūkstoša, un pamato.

**Mājasdarbs:** —

## 10-041 · Programma pēc specifikācijas: izstrāde
`prakse`

**Tēma:** Programmas izstrāde pēc dotas specifikācijas.
**SR:** Realizē specifikācijā aprakstīto funkcionalitāti un saglabā kodu repozitorijā.
**Standarts:** T.O.2.4.5. · T.O.2.4.13. · T.O.2.4.9.

**Gaita**
- 5' — specifikācijas nolasīšana, jautājumi
- 30' — izstrāde; skolotājs konsultē, bet risinājumu nedod
- 5' — commit ar jēgpilnu aprakstu

**Uzdevumi**
50. Realizē specifikācijā aprakstītās funkcijas. Šodienas mērķis: ievade un vismaz divas
   funkcijas strādā.
51. ★ Pievieno ievades validāciju arī tur, kur specifikācija to tieši neprasa, un pieraksti
   komentārā, kāpēc.

**Mājasdarbs:** commit ar paveikto

## 10-042 · Programma pēc specifikācijas: pabeigšana
`prakse`

**Tēma:** Programmas pabeigšana un pārbaude pret specifikāciju.
**SR:** Salīdzina savu programmu ar specifikāciju un novērš neatbilstības.
**Standarts:** T.O.2.4.5. · T.V.1.1.1.

**Gaita**
- 25' — pabeigšana
- 10' — **pašpārbaude**: iet cauri specifikācijai punkts pa punktam un atzīmē, kas izpildīts
- 5' — apmaināmies programmām pāros un pārbaudām viens otra darbu pret to pašu specifikāciju

**Uzdevumi**
52. Pabeidz programmu un izpildi pašpārbaudi pret specifikāciju.
53. Pieraksti, kuri punkti nav izpildīti un kāpēc.
54. ★ Atrodi klasesbiedra programmā vienu neatbilstību specifikācijai un norādi to
   cieņpilnā formā: kas prasīts, kas notiek, ko ieteiktu.

**Mājasdarbs:** gatavoties SV3

## 10-043 · SV3, 1. daļa
`pārbaudes darbs`

**Tēma:** Pārbaudes darbs: programma pēc specifikācijas.
**SR:** Patstāvīgi izstrādā programmu, kas atbilst dotai specifikācijai.
**Standarts:** viss bloks

**Gaita**
- 40' — darbs pie datora; commit ik pēc 10 minūtēm

**Materiāli:** SV3 — divi varianti, datora darbs (skat. `kurss/vertesana.md`)

**Mājasdarbs:** —

## 10-044 · SV3, 2. daļa
`pārbaudes darbs`

**Tēma:** Pārbaudes darbs: programma pēc specifikācijas. Pašpārbaude.
**SR:** Pabeidz programmu un pārbauda tās atbilstību specifikācijai.
**Standarts:** viss bloks

**Gaita**
- 30' — darba pabeigšana
- 10' — pašpārbaudes tabulas aizpildīšana un iesūtīšana

**Materiāli:** SV3 — turpinājums

**Mājasdarbs:** —

---

## Metodiskās piezīmes

- **`return` pret `print` ir bloka galvenā robeža.** Skolēns, kurš to nesaprot, uzrakstīs
  funkcijas, kas izvada, bet neatgriež, un tālāk nekas nesaliksies. 10-031 vērts pavadīt
  vairāk laika, nekā šķiet vajadzīgs, un atgriezties pie tā 10-033.
- **Funkciju nosaukumi ir darbības vārdi.** `aprekina_laukumu`, nevis `laukums`. Tas palīdz
  arī sadalīšanā: ja nosaukumā jāliek “un”, funkcija dara par daudz.
- **Specifikācija nav uzdevuma teksts.** 10-039 un 10-040 mērķis ir tieši tas, ka skolēns
  lasa dokumentu, kas rakstīts nevis viņam, bet izstrādātājam vispār. Pirmā reakcija būs
  “te nav pateikts, ko darīt” — tā ir pareizā reakcija, un no tās sākas 10-040 48. uzdevums.
- **SV3 ir divu stundu darbs.** Ja starp 10-043 un 10-044 ir pārtraukums vai cita diena,
  kods paliek repozitorijā un darbs turpinās no tā. Tieši tāpēc commit disciplīna ir
  vērtēšanas kritērijs, nevis ieteikums.
