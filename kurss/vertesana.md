# Vērtēšanas kārtība — programmēšana

## Vērtēšanas veidi

| | Kad | Kā vērtē |
| --- | --- | --- |
| **Diagnosticējošā** | Kursa un bloka sākumā | Bez vērtējuma; nosaka, ar ko sākt |
| **Formatīvā (FV)** | Bloka vidū, katru otro nedēļu | Atgriezeniskā saite, apguves līmenis (i/ni, %) |
| **Summatīvā (SV)** | Bloka noslēgumā | 10 ballu skala |

## Summatīvo darbu forma

Noklusējuma forma ir **pārbaudes darbs ar diviem variantiem**, klātienē, ar noteiktu laiku.
Iemesls ir vienkāršs: pārbaudes darbs parāda, ko skolēns **pats** zina un prot. Projektā
vienmēr ir vairāk laika, palīgu un rīku, tāpēc projekts vērtē citu — spēju novest darbu
līdz galam.

Katrs pārbaudes darbs sastāv no divām daļām:

1. **Rakstiskā daļa** (bez datora) — koda lasīšana un izpildes izsekošana, kļūdas
   atrašana, jēdzieni, īss koda fragments uz papīra.
2. **Praktiskā daļa** (pie datora) — programmas rakstīšana pēc dota apraksta.

Darbā **nav atļauti** AI rīki. Atļauta ir Python dokumentācija un w3schools — tieši tā,
kā to nosaka centralizētā eksāmena programma, lai skolēni pierod pie eksāmena apstākļiem.

Praktiskās daļas laikā kods jāsaglabā (commit) vismaz reizi 10 minūtēs. Darba pieaugums
commit vēsturē ir daļa no darba.

## Vērtējuma veidošanās

| Darbs | Īpatsvars |
| --- | --- |
| SV1–SV6 (6 pārbaudes darbi) | 80 % |
| Noslēguma projekts (bloks 06) | 20 % |

## Snieguma līmeņu apraksts (SLA)

Visos praktiskajos darbos programmēšanas labās prakses principu ievērošana tiek vērtēta
atsevišķi pēc šī apraksta (tāda pati skala kā centralizētajā eksāmenā):

| Sācis apgūt | Turpina apgūt | Apguvis | Apguvis padziļināti |
| --- | --- | --- | --- |
| Labās prakses principus lieto lielākajā daļā koda, bet nekonsekventi vai daļēji korekti | Lieto kopumā korekti un konsekventi, pieļaujot dažas neprecizitātes | Lieto korekti un konsekventi | Lieto vienmēr korekti un konsekventi, pats piedāvā un izmanto līdzīgus principus |

**Labās prakses principi:**

1. Katru atsevišķu priekšrakstu raksta jaunā rindā.
2. Koda loģiskās daļas atdala ar tukšu rindu.
3. Izmanto atkāpes, lai parādītu struktūru iekļaušanu citās struktūrās.
4. Izvairās no garām koda rindām.
5. Mainīgo un funkciju nosaukumus veido jēgpilnus.
6. Ar komentāriem skaidro koda loģiskās daļas.

## Kur glabājas darbi

Pārbaudes darbu varianti un vērtēšanas kritēriji **neatrodas šajā repozitorijā vispār**.
Tie ir atsevišķā privātā repozitorijā `sv-fv`:

```
sv-fv/10-klase/fv/   FV1, FV2 …   formatīvās pārbaudes
sv-fv/10-klase/sv/   SV1 …        varianti A un B, kritēriji un atbildes
```

Stundu ikdienas uzdevumi **nav** pārbaudes darbi — tie ir bloka `README.md` pie attiecīgās
stundas un ir publiski pieejami.

Formatīvās pārbaudes netiek publicētas tāpēc, ka iepriekš redzams uzdevums nemēra neko:
skolēns var atnākt ar jau sagatavotu risinājumu. Ja gribi kādu variantu vēlāk padarīt par
treniņu materiālu, nokopē to uz bloka katalogu. Kritērijus un atbildes nekopē nekad.

## Uzlabošana

Katru SV var uzlabot vienu reizi konsultāciju laikā divu nedēļu laikā pēc darba
saņemšanas. Uzlabotais vērtējums aizstāj iepriekšējo.

## Diferenciācija

Katrā stundā uzdevumi ir divos līmeņos:

- **B (bāze)** — jāprot visiem; ar šiem uzdevumiem strādā kopā;
- **★** — papilduzdevums tiem, kas bāzi paveic ātrāk. ★ uzdevumi neietekmē vērtējumu
  negatīvi, bet tiek ņemti vērā, veidojot semestra vērtējumu, un ir ieejas punkts
  algoritmu treniņu trasei (skat. `kurss/zvaigznu-trase.md`).

Pārbaudes darbos ★ līmeņa uzdevums ir pēdējais un dod punktus, kas ļauj sasniegt
augstāko vērtējumu, bet nav nepieciešams, lai iegūtu labu vērtējumu.
