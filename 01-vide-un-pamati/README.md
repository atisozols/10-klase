# 01. Darba vide, Git, mainīgie, zarošanās

**14 stundas (10-001 – 10-014)** · Standarta 1. temats “Kā uzrakstīt kodu pēc dotas specifikācijas?”

**Bloka mērķis:** iekārtot darba vietu un izstrādes vidi, uzrakstīt programmu, kas nolasa
ievadi, veic aprēķinu un pieņem lēmumu ar zarošanos, un saglabāt to versiju vadības sistēmā.

**Teorija un piemēri:** [`teorija.py`](teorija.py) · **Darba fails:** [`uzdevumi.py`](uzdevumi.py)
**Pārbaudes darbi:** privātajā `sv-fv` repozitorijā
**Noslēgums:** SV1 — papīra darbs (10-014)

<!-- TABULA:SAKUMS · pēc izmaiņām: python3 bin/tabula.py 01-vide-un-pamati/README.md && python3 bin/darbafails.py 01-vide-un-pamati -->

| Nr. | Tēma | Sasniedzamais rezultāts | Pārbaude |
| --- | --- | --- | --- |
| 10-001 | Programmēšanas jēdziens. Kursa uzbūve un vērtēšana. Ergonomiska darba vieta. | Nosauc, kas ir programmēšana un kur to lieto; iekārto savu darba vietu atbilstoši ergonomikas prasībām. |  |
| 10-002 | Izstrādes vide. Python un koda redaktors. Pirmā programma. | Uzstāda un palaiž izstrādes vidi; uzraksta un izpilda programmu, kas izvada tekstu. |  |
| 10-003 | Versiju vadība. GitHub repozitorijs, izmaiņu saglabāšana. | Izveido repozitoriju, saglabā (commit) un iesūta (push) savu kodu GitHub sistēmā. |  |
| 10-004 | Mainīgie. Deklarēšana, inicializēšana, jēgpilni nosaukumi. | Deklarē un inicializē mainīgo, piešķir tam vērtību un veido jēgpilnu nosaukumu. |  |
| 10-005 | Datu tipi. Vesels skaitlis, decimāldaļa, teksts, loģiskā vērtība. Tipu pārveide. | Nosaka mainīgā datu tipu un pārveido vērtību citā datu tipā. |  |
| 10-006 | Standarta ievade un izvade. Formatēta izvade. | Nolasa datus no lietotāja un izvada rezultātu saprotamā formātā. |  |
| 10-007 | Aritmētiskās darbības. Veselā dalīšana un atlikums. | Veic aprēķinus programmā, t. sk. lieto veselo dalīšanu un atlikumu. |  |
| 10-008 | Praktikums: aprēķinu programmas. | Uzraksta programmu, kas nolasa datus, veic aprēķinu un izvada rezultātu. | **FV1** (dators) |
| 10-009 | Salīdzināšanas operatori un loģiskās vērtības. | Pieraksta loģisku izteiksmi un nosaka tās vērtību. |  |
| 10-010 | Zarošanās. Nosacījuma konstrukcija if–else. | Lieto zarošanās konstrukciju, lai programma pieņemtu lēmumu atkarībā no datiem. |  |
| 10-011 | Vairāki nosacījumi. elif un ligzdoti nosacījumi. | Uzraksta programmu ar vairākiem savstarpēji izslēdzošiem nosacījumiem. |  |
| 10-012 | Loģiskie operatori and, or, not. | Apvieno vairākus nosacījumus vienā loģiskā izteiksmē. |  |
| 10-013 | Kļūdu paziņojumu lasīšana. Koda pieraksta stils un komentāri. | Izlasa kļūdas paziņojumu un izlabo kļūdu; noformē kodu atbilstoši labās prakses principiem. | **FV2** (papīrs) |
| 10-014 | Pārbaudes darbs: mainīgie, datu tipi, ievade/izvade, zarošanās. | Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā. | **SV1** |

<!-- TABULA:BEIGAS -->

---

## 10-001 · Programmēšanas jēdziens un darba vieta
`teorija`

**Tēma:** Programmēšanas jēdziens. Kursa uzbūve un vērtēšana. Ergonomiska darba vieta.
**SR:** Nosauc, kas ir programmēšana un kur to lieto; iekārto savu darba vietu atbilstoši ergonomikas prasībām.
**Standarts:** T.Li.3. · T.V.3.1.1. · T.O.3.1.1.

**Gaita**
- 10' — kur ikdienā slēpjas programmatūra; klase sameklē 20 piemērus vienā minūtē
- 10' — kursa uzbūve: 6 bloki, 6 pārbaudes darbi, GitHub, ★ uzdevumi
- 15' — pāros izpēta ergonomikas prasības, katrs uzraksta atgādni ar 5 darbībām
- 5' — vienojamies par darba vietas noteikumiem kabinetā

**Mājasdarbs:** —

## 10-002 · Izstrādes vide un pirmā programma
`prakse` · `teorija.py` ievads

**Tēma:** Izstrādes vide. Python un koda redaktors. Pirmā programma.
**SR:** Uzstāda un palaiž izstrādes vidi; uzraksta un izpilda programmu, kas izvada tekstu.
**Standarts:** T.O.2.3.2. · T.O.2.4.12.

**Gaita**
- 10' — kas ir interpretators; kāpēc tieši Python
- 10' — vides uzstādīšana un pārbaude, `print("Sveiks!")`
- 15' — uzdevumi
- 5' — kā izskatās kļūdas paziņojums; ko darīt, ja programma neiet

**Uzdevumi**
1. Uzraksti programmu, kas izvada trīs rindas: savu vārdu, klasi un skolu.
2. Uzraksti programmu, kas izvada savu vizītkarti rāmītī no zvaigznītēm:
   ```
   **********
   * Anna   *
   * 10.a   *
   **********
   ```
3. ★ Izvadi ASCII zīmējumu (māju, eglīti vai kaķi), kas aizņem vismaz 6 rindas. Atstarpēm
   jābūt precīzām, lai attēls neizjuktu.

**Mājasdarbs:** 2. uzdevums

## 10-003 · Versiju vadība un GitHub
`prakse`

**Tēma:** Versiju vadība. GitHub repozitorijs, izmaiņu saglabāšana.
**SR:** Izveido repozitoriju, saglabā (commit) un iesūta (push) savu kodu GitHub sistēmā.
**Standarts:** T.O.2.4.9. · T.Li.2.

**Gaita**
- 10' — kāpēc vajadzīga versiju vadība; parādām `gala_versija_2_final_JAUNAIS.py`
- 10' — konts, repozitorijs, licences izvēle
- 15' — commit un push no koda redaktora; izmaiņu vēstures apskate GitHub
- 5' — kā izskatās labs commit apraksts

**Uzdevumi**
4. Izveido repozitoriju `programmesana-10` un iesūta tajā iepriekšējās stundas programmu.
5. Izmaini programmu un izveido otro commit. Atrodi GitHub, kas tieši mainījās.
6. ★ Salīdzini MIT un GPL licences un pieraksti `README.md` failā, kuru izvēlējies un kāpēc.

**Mājasdarbs:** repozitorijā jābūt vismaz diviem commit

## 10-004 · Mainīgie
`prakse` · `teorija.py` §1

**Tēma:** Mainīgie. Deklarēšana, inicializēšana, jēgpilni nosaukumi.
**SR:** Deklarē un inicializē mainīgo, piešķir tam vērtību un veido jēgpilnu nosaukumu.
**Standarts:** T.O.2.4.13. · T.O.2.4.8.

**Gaita**
- 5' — mainīgais kā kastīte ar uzrakstu
- 10' — demo §1; nosaukumu likumi un mūsu vienošanās (`snake_case`, konstantes lielajiem)
- 20' — uzdevumi
- 5' — kurš nosaukums ir sliktāks un kāpēc

**Uzdevumi**
7. Izveido mainīgos savam vārdam, vecumam un vidējai atzīmei. Izvadi katru atsevišķā rindā
   tā, lai izvadē būtu redzams arī paskaidrojums, piemēram `Vecums: 16`.
8. Doti `a = 7` un `b = 3`. Izvadi to summu, starpību un reizinājumu, katru jaunā rindā.
9. Programmā ir nosaukumi `x`, `dat1`, `TEMP`, `mansSkaitlis`, `n`. Katram izdomā jēgpilnu
   nosaukumu mūsu stilā un pieraksti komentārā, ko tas glabā.
10. Izveido mainīgo `krajumi = 250`. Pieskaiti tam 40, tad atņem 75, izvadot rezultātu pēc
   katras darbības.
11. ★ Doti `a = 5` un `b = 9`. Samaini to vērtības vietām, **neizmantojot** trešo mainīgo.

**Mājasdarbs:** 10. uzdevums

## 10-005 · Datu tipi
`prakse` · `teorija.py` §2

**Tēma:** Datu tipi. Vesels skaitlis, decimāldaļa, teksts, loģiskā vērtība. Tipu pārveide.
**SR:** Nosaka mainīgā datu tipu un pārveido vērtību citā datu tipā.
**Standarts:** T.O.2.4.13. · T.O.2.4.10.

**Gaita**
- 5' — atkārtojums: kas ir mainīgais
- 10' — demo §2: četri tipi, `type()`, konversija
- 20' — uzdevumi
- 5' — kāpēc `"5" + 5` ir kļūda, bet `"5" * 3` nav

**Uzdevumi**
12. Izveido pa vienam mainīgajam katram no četriem tipiem. Izvadi katra vērtību un tipu ar `type()`.
13. Dots `teksts = "125"`. Pārveido to par veselu skaitli, pieskaiti 25 un izvadi rezultātu.
14. Programma satur kļūdu. Paskaidro komentārā, kāpēc tā nestrādā, un izlabo:
   ```python
   vecums = input("Cik tev gadu? ")
   print("Pēc gada tev būs " + vecums + 1)
   ```
15. Dots `cena = 4.678`. Izvadi to, noapaļotu līdz diviem cipariem, formātā `Cena: 4.68 EUR`.
16. ★ Kas notiek, izpildot `int("3.7")`? Atrodi dokumentācijā, kāpēc, un pieraksti komentārā.
   Tad uzraksti rindu, kas tomēr iegūst skaitli 3 no virknes `"3.7"`.

**Mājasdarbs:** 14. uzdevums

## 10-006 · Ievade un izvade
`prakse` · `teorija.py` §3

**Tēma:** Standarta ievade un izvade. Formatēta izvade.
**SR:** Nolasa datus no lietotāja un izvada rezultātu saprotamā formātā.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — ko lietotājs redz un ko programma saņem
- 10' — demo §3: `input()` vienmēr atgriež tekstu; f-virknes
- 20' — uzdevumi
- 5' — laba un slikta ievades uzvedne

**Uzdevumi**
17. Programma prasa lietotāja vārdu un sasveicinās: `Sveika, Anna!`
18. Programma prasa divus veselus skaitļus un izvada to summu.
19. Programma prasa preces cenu un daudzumu un izvada kopsummu formātā `Kopā: 12.50 EUR`.
20. Programma prasa dzimšanas gadu un izvada, cik gadu cilvēkam paliks 2030. gadā.
21. Programma prasa taisnstūra malas un izvada laukumu un perimetru divās rindās.
22. ★ Programma prasa trīs preču nosaukumus un cenas un izvada tās tabulā ar izlīdzinātu
   cenu kolonnu:
   ```
   Piens          1.09
   Maize          2.45
   Sviests        4.20
   ```

**Mājasdarbs:** 19. uzdevums

## 10-007 · Aritmētiskās darbības
`prakse` · `teorija.py` §4

**Tēma:** Aritmētiskās darbības. Veselā dalīšana un atlikums.
**SR:** Veic aprēķinus programmā, t. sk. lieto veselo dalīšanu un atlikumu.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — darbību secība, iekavas
- 10' — demo §4: `/` pret `//` pret `%`
- 20' — uzdevumi
- 5' — kur ikdienā noder atlikums (pāra/nepāra, pēdējais cipars, laiks)

**Uzdevumi**
23. Programma prasa skaitli un izvada tā kvadrātu un kubu.
24. Programma prasa divus skaitļus un izvada dalījumu, veselo dalījumu un atlikumu.
25. Programma prasa trīs vērtējumus un izvada vidējo atzīmi ar vienu ciparu aiz komata.
26. Programma prasa divciparu skaitli un izvada tā ciparu summu.
   _Norāde: pēdējo ciparu dod `% 10`, pirmo — `// 10`._
27. Programma prasa cenu bez PVN un izvada cenu ar PVN (21 %). Likmi glabā konstantē.
28. ★ Programma prasa sekunžu skaitu un izvada to formātā `2 h 15 min 30 s`.

**Mājasdarbs:** 25. uzdevums

## 10-008 · Praktikums: aprēķinu programmas
`prakse` · FV1 (dators)

**Tēma:** Praktikums: aprēķinu programmas.
**SR:** Uzraksta programmu, kas nolasa datus, veic aprēķinu un izvada rezultātu.
**Standarts:** T.O.2.4.13. · T.O.2.4.8.

**Gaita**
- 5' — uzdevumu nolasīšana, kritēriju pārrunāšana
- 30' — patstāvīgs darbs, skolotājs konsultē individuāli
- 5' — **FV1** pie datora: trīs īsi uzdevumi, lai redzētu, kas vēl jāatkārto

**Uzdevumi**
29. **Kafejnīcas rēķins.** Programma prasa trīs preču cenas, saskaita tās, aprēķina 10 %
   dzeramnaudu un izvada summu, dzeramnaudu un kopā maksājamo.
30. **Degvielas patēriņš.** Programma prasa nobraukto attālumu (km) un patērēto degvielu (l)
   un izvada patēriņu uz 100 km ar diviem cipariem aiz komata.
31. **Klases statistika.** Programma prasa zēnu un meiteņu skaitu un izvada kopējo skaitu un
   meiteņu īpatsvaru procentos.
32. ★ Papildini 29. uzdevumu tā, lai programma pārbaudītu, vai cenas nav negatīvas, un
   negatīvas ievades gadījumā izvadītu paziņojumu, nevis rēķinātu tālāk.

**Mājasdarbs:** pabeigt un iesūtīt repozitorijā

## 10-009 · Loģiskās izteiksmes
`prakse` · `teorija.py` §5

**Tēma:** Salīdzināšanas operatori un loģiskās vērtības.
**SR:** Pieraksta loģisku izteiksmi un nosaka tās vērtību.
**Standarts:** T.O.2.4.13. · T.Li.2.

**Gaita**
- 5' — patiess/aplams ikdienā; kur programmā rodas True un False
- 10' — demo §5: seši operatori; `=` pret `==`
- 20' — uzdevumi
- 5' — mutiska izteiksmju vērtību pārbaude visai klasei

**Uzdevumi**
33. Pieraksti kā loģiskas izteiksmes un izvadi vērtības: (a) 15 ir lielāks par 10;
   (b) 7 nav vienāds ar 7.0; (c) `"abc"` ir vienāds ar `"ABC"`.
34. Programma prasa skaitli un izvada `True` vai `False` atkarībā no tā, vai tas ir pāra.
35. Programma prasa divus skaitļus un izvada, vai pirmais dalās ar otro bez atlikuma.
36. Nepalaižot programmu, pieraksti, ko izvadīs katra rinda. Tad pārbaudi:
   ```python
   print(5 > 3)
   print(5 >= 5)
   print(10 % 3 == 1)
   print("a" < "b")
   print(not (4 > 2))
   ```
37. ★ Pieraksti **vienu** izteiksmi, kas nosaka, vai gads ir garais gads (dalās ar 4, bet ne
   ar 100, izņemot gadījumu, kad dalās ar 400).

**Mājasdarbs:** 35. uzdevums

## 10-010 · Zarošanās if–else
`prakse` · `teorija.py` §6

**Tēma:** Zarošanās. Nosacījuma konstrukcija if–else.
**SR:** Lieto zarošanās konstrukciju, lai programma pieņemtu lēmumu atkarībā no datiem.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — blokshēma uz tāfeles: lēmums ar divām izejām
- 10' — demo §6; **atkāpe ir sintakse, nevis noformējums**
- 20' — uzdevumi
- 5' — kas notiek, ja atkāpe ir nepareiza

**Uzdevumi**
38. Programma prasa skaitli un izvada, vai tas ir pozitīvs vai negatīvs.
39. Programma prasa vecumu un izvada `Pilngadīgs` vai `Nepilngadīgs`.
40. Programma prasa paroli. Ja tā ir garāka par 8 simboliem, izvada `Parole ir pietiekami
   gara`, citādi — cik simbolu vēl trūkst.
41. Programma prasa divus skaitļus un izvada lielāko. Ja tie vienādi — `Skaitļi ir vienādi`.
42. ★ Programma prasa trīs malu garumus un nosaka, vai no tām var izveidot trijstūri
   (katras divas malas kopā garākas par trešo).

**Mājasdarbs:** 40. uzdevums

## 10-011 · elif un ligzdoti nosacījumi
`prakse` · `teorija.py` §7

**Tēma:** Vairāki nosacījumi. elif un ligzdoti nosacījumi.
**SR:** Uzraksta programmu ar vairākiem savstarpēji izslēdzošiem nosacījumiem.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — kāpēc vairāki `if` nav tas pats, kas `elif`
- 10' — demo §7: pārbaudes secība; ligzdots nosacījums
- 20' — uzdevumi
- 5' — kā secība maina rezultātu

**Uzdevumi**
43. Programma prasa skaitli un izvada `Pozitīvs`, `Negatīvs` vai `Nulle`.
44. Programma prasa mēneša numuru (1–12) un izvada gadalaiku.
45. Programma prasa temperatūru un izvada apģērba ieteikumu četrās pakāpēs.
46. Programma prasa dienas numuru (1–7) un izvada nedēļas dienas nosaukumu; ja skaitlis nav
   no 1 līdz 7 — paziņojumu par nederīgu ievadi.
47. ★ Programma prasa procentus (0–100) un izvada vērtējumu ballēs pēc skolas skalas.
   Pārbaudi robežvērtības un pieraksti komentārā, kuras pārbaudīji.

**Mājasdarbs:** 44. uzdevums

## 10-012 · Loģiskie operatori
`prakse` · `teorija.py` §8

**Tēma:** Loģiskie operatori and, or, not.
**SR:** Apvieno vairākus nosacījumus vienā loģiskā izteiksmē.
**Standarts:** T.O.2.4.13.

**Gaita**
- 5' — patiesuma tabula uz tāfeles
- 10' — demo §8; `13 <= vecums <= 19` īsais pieraksts
- 20' — uzdevumi
- 5' — kā vienkāršot garu nosacījumu

**Uzdevumi**
48. Programma prasa vecumu un izvada `Pusaudzis`, ja vecums ir no 13 līdz 19.
49. Programma prasa temperatūru un vai līst (`ja`/`ne`) un izvada, vai var iet ārā bez mēteļa.
50. Programma prasa lietotājvārdu un paroli. Piekļuvi dod tikai tad, ja lietotājvārds ir
   `admin` **un** parole pareiza; citādi izvada, kas tieši nesakrīt.
51. Programma prasa vecumu un vai ir parādi (`ja`/`ne`) un nosaka, vai skolēns var kārtot
   eksāmenu (vismaz 16 gadi un bez parādiem).
52. ★ Pārraksti tā, lai būtu tikai **viens** `if` ar vienu izteiksmi:
   ```python
   if vecums >= 18:
       if ir_licence:
           if not ir_sods:
               print("Drīkst vadīt")
   ```

**Mājasdarbs:** 49. uzdevums

## 10-013 · Kļūdas, stils un komentāri
`jaukta` · FV2 (papīrs)

**Tēma:** Kļūdu paziņojumu lasīšana. Koda pieraksta stils un komentāri.
**SR:** Izlasa kļūdas paziņojumu un izlabo kļūdu; noformē kodu atbilstoši labās prakses principiem.
**Standarts:** T.O.2.4.8. · T.O.2.4.10. · T.Li.2.

**Gaita**
- 10' — kļūdas paziņojuma uzbūve: kur meklēt rindas numuru; sintakses pret izpildlaika kļūdu
- 10' — seši labās prakses principi (`kurss/vertesana.md`), demo §9
- 15' — uzdevumi
- 5' — kas būs pārbaudes darbā

**Uzdevumi**
53. Atrodi un izlabo trīs kļūdas:
   ```python
   vards = input("Ievadi vārdu: )
   vecums = int(input("Ievadi vecumu: "))
   if vecums > 18
       print("Sveiks, " + vards)
   ```
54. Programma palaižas, bet strādā nepareizi. Atrodi loģisko kļūdu:
   ```python
   temperatura = int(input("Temperatūra: "))
   if temperatura > 15:
       print("Silts")
   elif temperatura > 25:
       print("Karsts")
   else:
       print("Auksts")
   ```
55. Programma strādā pareizi, bet ir slikti noformēta. Pārraksti to, ievērojot visus sešus
   labās prakses principus:
   ```python
   a=int(input("a: "));b=int(input("b: "))
   if a>b:print(a)
   else:print(b)
   ```
56. ★ Uzraksti programmu (10–15 rindas), kurā ar nodomu ir **tieši trīs** kļūdas: viena
   sintakses, viena izpildlaika un viena loģiskā. Iedod klasesbiedram. Faila beigās
   komentārā pieraksti, kuras tās ir.

**Mājasdarbs:** atkārtot bloka jēdzienus

## 10-014 · Pārbaudes darbs
`pārbaudes darbs`

**Tēma:** Pārbaudes darbs: mainīgie, datu tipi, ievade/izvade, zarošanās.
**SR:** Demonstrē bloka sasniedzamos rezultātus patstāvīgā darbā.
**Standarts:** viss bloks

**Gaita**
- 40' — darbs uz papīra, datori aizvērti; kods jāraksta ar roku

**Materiāli:** SV1 — divi varianti, papīra darbs (skat. `kurss/vertesana.md`)

**Mājasdarbs:** —

---

## Metodiskās piezīmes

- **Mainīgo nosaukumi.** No pirmās stundas prasām jēgpilnus nosaukumus un vienotu stilu
  (`snake_case`), konstantēm `LIELIE_BURTI`. Vēlāk pārmācīt ir grūtāk nekā ieviest uzreiz.
- **Git no pirmās nedēļas.** 10-003 pietiek ar koda redaktorā iebūvēto pogu (commit + push).
  Komandrinda un licences ienāk 03. blokā.
- **`input()` atgriež tekstu.** Bloka biežākā kļūda. 10-006 un 10-007 vairākas reizes
  jāatgriežas pie `int(input(...))`.
- **Papīrs un dators nejaucas.** Pārbaudes darbs ir vai nu viens, vai otrs. Ja datori ir
  vaļā, tad prasība “neizpildi kodu” nav izpildāma. Šī bloka SV1 ir papīra darbs, tāpēc
  10-013 jāpaspēj pavingrināties rakstīt kodu ar roku uz tāfeles vai burtnīcā.
- **Atkāpes.** Python atkāpe nav noformējums, bet sintakse. 10-010 tam jāvelta atsevišķs
  brīdis, citādi 02. blokā ar cikliem būs haoss.
