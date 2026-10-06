# ==========================================================
# 01. DARBA VIDE, GIT, MAINĪGIE, ZAROŠANĀS — DARBA FAILS
# ==========================================================
# Šeit raksti savus risinājumus.
# Teorija, piemēri un atgādne: teorija.py
# Uzdevumu numuri iet cauri visam blokam.
# ==========================================================


# ----------------------------------------------------------
# 10-002 · Izstrādes vide un pirmā programma
# ----------------------------------------------------------

# 1. Uzraksti programmu, kas izvada trīs rindas: savu vārdu, klasi un skolu.

# print("Atis")
# print("Tukuma Raiņa Valsts ģimnāzija")
# print("12.c")

# 2. Uzraksti programmu, kas izvada savu vizītkarti rāmītī no zvaigznītēm:
#    **********
#    * Atis   *
#    * 12.c   *
#    **********

# print("**********")
# print("* Atis   *") 
# print("* 12.c   *")
# print("**********")


# 3. ★ Izvadi ASCII zīmējumu (māju, eglīti vai kaķi), kas aizņem vismaz 6 rindas. Atstarpēm
#    jābūt precīzām, lai attēls neizjuktu.





# ----------------------------------------------------------
# 10-003 · Versiju vadība un GitHub
# ----------------------------------------------------------

# 4. Izveido repozitoriju programmesana-10 un iesūta tajā iepriekšējās stundas programmu.




# 5. Izmaini programmu un izveido otro commit. Atrodi GitHub, kas tieši mainījās.




# 6. ★ Salīdzini MIT un GPL licences un pieraksti README.md failā, kuru izvēlējies un kāpēc.





# ----------------------------------------------------------
# 10-004 · Mainīgie
# ----------------------------------------------------------

# 7. Izveido mainīgos savam vārdam, vecumam un vidējai atzīmei. Izvadi katru atsevišķā rindā
#    tā, lai izvadē būtu redzams arī paskaidrojums, piemēram Vecums: 16.

# vecums = 26
# print("Vecums", vecums, "teksts turpinās")
# print(f"Vecums: {vecums}")

# 8. Doti a = 7 un b = 3. Izvadi to summu, starpību un reizinājumu, katru jaunā rindā.

# a = 7
# b = 3
# print(a + b)
# print(a - b)
# print(a * b)

# 9. Programmā ir nosaukumi x, dat1, TEMP, mansSkaitlis, n. Katram izdomā jēgpilnu
#    nosaukumu mūsu stilā un pieraksti komentārā, ko tas glabā.

# vecums = 16 # nevis x
# datoraMarka = "Apple" # nevis dat1
# TEMPERATURA = 13 # nevis TEMP
# speletajaNumurs = 5 # nevis mansSkaitlis
# skolenuSkaits = 13 # nevis n

# 10. Izveido mainīgo krajumi = 250. Pieskaiti tam 40, tad atņem 75, izvadot rezultātu pēc
#    katras darbības.

# krajumi = 250
# krajumi = krajumi + 40
# krajumi = krajumi - 75
# print(krajumi)

# 11. ★ Doti a = 5 un b = 9. Samaini to vērtības vietām, neizmantojot trešo mainīgo.

# a = 5
# b = 9
# print(a, b)
# a, b = b, a
# print(a, b)

# ----------------------------------------------------------
# 10-005 · Datu tipi
# ----------------------------------------------------------

# 12. Izveido pa vienam mainīgajam katram no četriem tipiem. Izvadi katra vērtību un tipu ar type().

# inventory = 23
# koeficients = 7.4
# status = "paid"
# found = True

# print(f"{inventory} datu tips ir {type(inventory)}")

# print(type(koeficients))
# print(type(status))
# print(type(found))

# 13. Dots teksts = "125". Pārveido to par veselu skaitli, pieskaiti 25 un izvadi rezultātu.

# teksts = "125"
# skaitlis = int(teksts)
# skaitlis = skaitlis + 25
# print(skaitlis)

# 14. Programma satur kļūdu. Paskaidro komentārā, kāpēc tā nestrādā, un izlabo:

# vecums = int(input("Cik tev gadu? "))
# print(f"Pēc gada tev būs {vecums + 1}")

# 15. Dots cena = 4.678. Izvadi to, noapaļotu līdz diviem cipariem, formātā Cena: 4.68 EUR.

# cena = 4.678
# print(f"{round(cena, 2)}")

# 16. ★ Kas notiek, izpildot int("3.7")? Atrodi dokumentācijā, kāpēc, un pieraksti komentārā.
#    Tad uzraksti rindu, kas tomēr iegūst skaitli 3 no virknes "3.7".

# ----------------------------------------------------------
# 10-006 · Ievade un izvade
# ----------------------------------------------------------

# 17. Programma prasa lietotāja vārdu un sasveicinās: Sveika, Anna!




# 18. Programma prasa divus veselus skaitļus un izvada to summu.




# 19. Programma prasa preces cenu un daudzumu un izvada kopsummu formātā Kopā: 12.50 EUR.




# 20. Programma prasa dzimšanas gadu un izvada, cik gadu cilvēkam paliks 2030. gadā.




# 21. Programma prasa taisnstūra malas un izvada laukumu un perimetru divās rindās.




# 22. ★ Programma prasa trīs preču nosaukumus un cenas un izvada tās tabulā ar izlīdzinātu
#    cenu kolonnu:
#    Piens          1.09
#    Maize          2.45
#    Sviests        4.20


# ----------------------------------------------------------
# 10-007 · Aritmētiskās darbības
# ----------------------------------------------------------

# 23. Programma prasa skaitli un izvada tā kvadrātu un kubu.




# 24. Programma prasa divus skaitļus un izvada dalījumu, veselo dalījumu un atlikumu.




# 25. Programma prasa trīs vērtējumus un izvada vidējo atzīmi ar vienu ciparu aiz komata.




# 26. Programma prasa divciparu skaitli un izvada tā ciparu summu.
#    Norāde: pēdējo ciparu dod % 10, pirmo — // 10.




# 27. Programma prasa cenu bez PVN un izvada cenu ar PVN (21 %). Likmi glabā konstantē.




# 28. ★ Programma prasa sekunžu skaitu un izvada to formātā 2 h 15 min 30 s.

# s = int(input("ievadi sekundes: "))
# h = s // 3600
# atlikums_pec_h = s % 3600
# m = atlikums_pec_h // 60
# s = atlikums_pec_h % 60

# print(f"{h}h {m}m {s}s")

# ----------------------------------------------------------
# 10-008 · Praktikums: aprēķinu programmas
# ----------------------------------------------------------

# 29. Kafejnīcas rēķins. Programma prasa trīs preču cenas, saskaita tās, aprēķina 10 %
#    dzeramnaudu un izvada summu, dzeramnaudu un kopā maksājamo.




# 30. Degvielas patēriņš. Programma prasa nobraukto attālumu (km) un patērēto degvielu (l)
#    un izvada patēriņu uz 100 km ar diviem cipariem aiz komata.




# 31. Klases statistika. Programma prasa zēnu un meiteņu skaitu un izvada kopējo skaitu un
#    meiteņu īpatsvaru procentos.




# 32. ★ Papildini 29. uzdevumu tā, lai programma pārbaudītu, vai cenas nav negatīvas, un
#    negatīvas ievades gadījumā izvadītu paziņojumu, nevis rēķinātu tālāk.





# ----------------------------------------------------------
# 10-009 · Loģiskās izteiksmes
# ----------------------------------------------------------

# 33. Pieraksti kā loģiskas izteiksmes un izvadi vērtības: (a) 15 ir lielāks par 10;
#    (b) 7 nav vienāds ar 7.0; (c) "abc" ir vienāds ar "ABC".

# a = 15 > 10
# b = 7 != 7.0
# c = "abc" == "ABC"
# print(a, b, c)

# 34. Programma prasa skaitli un izvada True vai False atkarībā no tā, vai tas ir pāra.

# skaitlis = int(input("skaitlis: "))
# print(skaitlis % 2 == 0)

# 35. Programma prasa divus skaitļus un izvada, vai pirmais dalās ar otro bez atlikuma.



# 36. Nepalaižot programmu, pieraksti, ko izvadīs katra rinda. Tad pārbaudi:
# print(5 > 3)
# print(5 >= 5)
# print(10 % 3 == 1)
# print("a" < "b")
# print(not (4 > 2))


# 37. ★ Pieraksti vienu izteiksmi, kas nosaka, vai gads ir garais gads (dalās ar 4, bet ne
#    ar 100, izņemot gadījumu, kad dalās ar 400).

y = 2400

izteiksme1 = y % 4 == 0 and y % 100 != 0
izteiksme2 = y % 4 == 0 and y % 100 == 0 and y % 400 == 0

print(izteiksme1 or izteiksme2)

# ----------------------------------------------------------
# 10-010 · Zarošanās if–else
# ----------------------------------------------------------

# 38. Programma prasa skaitli un izvada, vai tas ir pozitīvs vai negatīvs.




# 39. Programma prasa vecumu un izvada Pilngadīgs vai Nepilngadīgs.




# 40. Programma prasa paroli. Ja tā ir garāka par 8 simboliem, izvada `Parole ir pietiekami
#    gara`, citādi — cik simbolu vēl trūkst.

parole = input("ievadi paroli: ")

if len(parole) == 8:
    print("Vēl trūkst 1 simbols")
elif len(parole) > 8:
    print("Parole ir pietiekami gara")
else:
    print(f"Vēl trūkst {9 - len(parole)} simboli")

# 41. Programma prasa divus skaitļus un izvada lielāko. Ja tie vienādi — Skaitļi ir vienādi.

skaitlis1 = int(input("ievadi skaitli:"))
skaitlis2 = int(input("ievadi skaitli:"))

if skaitlis1 > skaitlis2:
    print()

# 42. ★ Programma prasa trīs malu garumus un nosaka, vai no tām var izveidot trijstūri
#    (katras divas malas kopā garākas par trešo).


# ----------------------------------------------------------
# 10-011 · elif un ligzdoti nosacījumi
# ----------------------------------------------------------

# 43. Programma prasa skaitli un izvada Pozitīvs, Negatīvs vai Nulle.




# 44. Programma prasa mēneša numuru (1–12) un izvada gadalaiku.




# 45. Programma prasa temperatūru un izvada apģērba ieteikumu četrās pakāpēs.




# 46. Programma prasa dienas numuru (1–7) un izvada nedēļas dienas nosaukumu; ja skaitlis nav
#    no 1 līdz 7 — paziņojumu par nederīgu ievadi.




# 47. ★ Programma prasa procentus (0–100) un izvada vērtējumu ballēs pēc skolas skalas.
#    Pārbaudi robežvērtības un pieraksti komentārā, kuras pārbaudīji.





# ----------------------------------------------------------
# 10-012 · Loģiskie operatori
# ----------------------------------------------------------

# 48. Programma prasa vecumu un izvada Pusaudzis, ja vecums ir no 13 līdz 19.




# 49. Programma prasa temperatūru un vai līst (ja/ne) un izvada, vai var iet ārā bez mēteļa.




# 50. Programma prasa lietotājvārdu un paroli. Piekļuvi dod tikai tad, ja lietotājvārds ir
#    admin un parole pareiza; citādi izvada, kas tieši nesakrīt.




# 51. Programma prasa vecumu un vai ir parādi (ja/ne) un nosaka, vai skolēns var kārtot
#    eksāmenu (vismaz 16 gadi un bez parādiem).




# 52. ★ Pārraksti tā, lai būtu tikai viens if ar vienu izteiksmi:
#    if vecums >= 18:
#        if ir_licence:
#            if not ir_sods:
#                print("Drīkst vadīt")





# ----------------------------------------------------------
# 10-013 · Kļūdas, stils un komentāri
# ----------------------------------------------------------

# 53. Atrodi un izlabo trīs kļūdas:
#    vards = input("Ievadi vārdu: )
#    vecums = int(input("Ievadi vecumu: "))
#    if vecums > 18
#        print("Sveiks, " + vards)




# 54. Programma palaižas, bet strādā nepareizi. Atrodi loģisko kļūdu:
#    temperatura = int(input("Temperatūra: "))
#    if temperatura > 15:
#        print("Silts")
#    elif temperatura > 25:
#        print("Karsts")
#    else:
#        print("Auksts")




# 55. Programma strādā pareizi, bet ir slikti noformēta. Pārraksti to, ievērojot visus sešus
#    labās prakses principus:
#    a=int(input("a: "));b=int(input("b: "))
#    if a>b:print(a)
#    else:print(b)




# 56. ★ Uzraksti programmu (10–15 rindas), kurā ar nodomu ir tieši trīs kļūdas: viena
#    sintakses, viena izpildlaika un viena loģiskā. Iedod klasesbiedram. Faila beigās
#    komentārā pieraksti, kuras tās ir.
