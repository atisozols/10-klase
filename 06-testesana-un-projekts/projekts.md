# Noslēguma projekts

**Izstrādes laiks:** 10-088 – 10-097 (10 stundas) · **Aizstāvēšana:** 10-099, 10-100
**Vērtējums:** SV6

Izvēlies **vienu** no trim specifikācijām. Visas ir vienādas grūtības pakāpes — izvēlies to,
kas tev pašam šķiet interesantāka.

Projekts jāizstrādā **individuāli**, savā GitHub repozitorijā. Repozitorijā jābūt:

| Datne | Kas tajā ir | Kad |
| --- | --- | --- |
| programmas kods | pati programma | visu laiku |
| `PLANS.md` | darbu saraksts, blokshēma vai pseidokods | 10-088 |
| `TESTI.md` | testa plāns un rezultāti | 10-094 |
| `README.md` | apraksts un lietošanas pamācība | 10-096 |

Katras izstrādes stundas beigās — commit.

---

## 1. specifikācija: Treniņu dienasgrāmata

### Mērķis
Programma palīdz sportistam pierakstīt treniņus un redzēt savu progresu.

### Funkcionālās prasības

1. Programma piedāvā izvēlni ar darbībām: pievienot treniņu, apskatīt visus, apskatīt
   statistiku, iziet.
2. Pievienojot treniņu, programma prasa datumu, sporta veidu, ilgumu minūtēs un pašsajūtu
   skalā no 1 līdz 5.
3. Visi treniņi tiek saglabāti CSV datnē un ir pieejami arī pēc programmas aizvēršanas.
4. Statistika izvada: kopējo treniņu skaitu, kopējo laiku, vidējo ilgumu, biežāko sporta
   veidu un vidējo pašsajūtu.
5. Programma pārbauda ievadi: ilgumam jābūt lielākam par 0, pašsajūtai no 1 līdz 5.
   Nederīgas ievades gadījumā programma prasa atkārtoti un neavarē.
6. Treniņu sarakstu var izvadīt sakārtotu pēc datuma vai pēc ilguma.

---

## 2. specifikācija: Klases bibliotēka

### Mērķis
Programma palīdz klasei uzskaitīt grāmatas un to, kurš kuru ir paņēmis.

### Funkcionālās prasības

1. Programma piedāvā izvēlni: pievienot grāmatu, izsniegt grāmatu, atgriezt grāmatu,
   apskatīt sarakstu, apskatīt statistiku, iziet.
2. Pievienojot grāmatu, programma prasa nosaukumu, autoru un izdošanas gadu.
3. Visas grāmatas un izsniegumi tiek saglabāti CSV datnē.
4. Izsniedzot grāmatu, programma prasa skolēna vārdu un atzīmē grāmatu kā aizņemtu.
   Jau aizņemtu grāmatu izsniegt nedrīkst — programma par to paziņo.
5. Saraksts izvada visas grāmatas ar statusu (pieejama / pie kā aizņemta).
6. Statistika izvada: cik grāmatu kopā, cik aizņemtas, vecākā un jaunākā grāmata,
   biežākais autors.
7. Programma pārbauda ievadi: gadam jābūt no 1500 līdz šodienai.

---

## 3. specifikācija: Izdevumu uzskaite

### Mērķis
Programma palīdz skolēnam sekot līdzi saviem izdevumiem un ietaupījumiem.

### Funkcionālās prasības

1. Programma piedāvā izvēlni: pievienot izdevumu, pievienot ienākumu, apskatīt visus
   ierakstus, apskatīt kopsavilkumu, iziet.
2. Pievienojot ierakstu, programma prasa datumu, kategoriju (ēdiens, transports, izklaide,
   cits), summu un īsu aprakstu.
3. Visi ieraksti tiek saglabāti CSV datnē.
4. Kopsavilkums izvada: kopējos ienākumus, kopējos izdevumus, atlikumu un izdevumu
   sadalījumu pa kategorijām ar procentiem.
5. Programma izvada brīdinājumu, ja izdevumi pārsniedz ienākumus.
6. Programma pārbauda ievadi: summai jābūt lielākai par 0, kategorijai jābūt no saraksta.
7. Ierakstus var izvadīt, filtrētus pēc kategorijas.

---

## Kopīgās prasības visām specifikācijām

- programma sadalīta **funkcijās**; galvenā daļa nav garāka par 25 rindām;
- funkcijas, kas kaut ko aprēķina, **atgriež** vērtību, nevis izvada to;
- dati tiek saglabāti datnē un nolasīti atpakaļ;
- ievades validācija tur, kur specifikācija to prasa;
- kods atbilst sešiem labās prakses principiem;
- `README.md`, `PLANS.md` un `TESTI.md` ir aizpildīti.

## Kā tiek vērtēts

Vērtē gan programmu, gan aizstāvēšanu. Aizstāvēšanā tev būs jāparāda, kā programma strādā,
jāatbild uz jautājumiem par savu kodu un **jāveic tajā neliela izmaiņa uz vietas**.

Programma, kuru tu nespēj paskaidrot, netiek novērtēta neatkarīgi no tā, cik labi tā strādā.
