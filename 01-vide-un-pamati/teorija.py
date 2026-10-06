# ============================================================
# 01. BLOKS — DARBA VIDE, MAINĪGIE, ZAROŠANĀS
# ============================================================
# Šis ir tas pats fails, ko rakstām kopā stundā.
# Katra sadaļa atbilst vienai stundai. Piemēri ir komentāros —
# stundā tos atkomentējam un palaižam.
#
# Programmas palaišana:  python3 pamati.py
# Dokumentācija:         https://docs.python.org/3/
# Komentārs  # ?  nozīmē: vispirms uzmini, ko rinda izvadīs, tikai tad palaid.
# ============================================================


# ============================================================
# 1. MAINĪGIE                                          [S04]
# ============================================================
# Mainīgais ir vieta atmiņā, kurai ir NOSAUKUMS un VĒRTĪBA.
#
#   vards = "Anna"
#   ^       ^
#   |       vērtība
#   nosaukums
#
# Nosaukuma likumi Python valodā:
#   - sākas ar burtu vai _
#   - bez atstarpēm, bez garumzīmēm
#   - lielie un mazie burti ir dažādi: skaits != Skaits
#
# Mūsu vienošanās visā kursā:
#   - nosaukums apraksta JĒGU, nevis tipu:  vecums, nevis x vai int1
#   - vairāki vārdi ar apakšsvītru:         videja_atzime
#   - vairāki vārdi ar lielo burtu, sākot no otrā vārda:    videjaAtzime
#   - konstantes ar lielajiem burtiem:      PVN_LIKME

vards = "Anna"
vecums = 16
videja_atzime = 8.4
PVN_LIKME = 0.21

# print(vards)
# print(vecums)

# Vērtību var nomainīt jebkurā brīdī — tāpēc jau tas ir "mainīgais":
# vecums = vecums + 1
# print(vecums)
# print(vards)

# ============================================================
# 2. DATU TIPI                                         [S05]
# ============================================================
# int   — vesels skaitlis(integer)          10, -3, 0
# float — decimāldaļa(floating point)       3.14, -0.5
# str   — teksts (simbolu virkne)(string)   "Anna", "10"
# bool  — loģiskā vērtība(boolean)          True, False

skaits = 10          # int
cena = 4.99          # float
uzvards = "Kalniņa"  # str
ir_skolens = True    # bool

# print(type(skaits))
# print(type(cena))
# print(type(uzvards))
# print(type(ir_skolens))

# Tipu pārveide (konversija):
# print(int("42") + 1)      # 43   — teksts par skaitli
# print(str(42) + "1")      # 421  — skaitlis par tekstu
# print(float("3.5") * 2)   # 7.0

# Kā tu domā, kas notiks šeit?
# print("5" + 5)            # ?

# Un šis nostrādā, bet varbūt ne tā, kā gaidīts:
# print("5" * 3)            # ?


# ============================================================
# 3. IEVADE UN IZVADE                                  [S06]
# ============================================================
# input() APTUR programmu un gaida, līdz lietotājs kaut ko ieraksta.
# SVARĪGI: input() VIENMĒR atgriež tekstu (str), pat ja ievadīts skaitlis.

# vards = input("Ievadi savu vārdu: ")
# print("Sveiks, " + vards + "!")

# Ja vajag skaitli, tas jāpārveido uzreiz:
# vecums = int(input("Ievadi savu vecumu gados: "))
# print(vecums + 1)

# Formatēta izvade ar f-virkni (f-string) — ērtākais veids:
# print(f"{vards} ir {vecums} gadus vecs")
# print(f"Cena ar PVN: {cena * (1 + PVN_LIKME):.2f} EUR")

# Laba ievades uzvedne pasaka, KO un KĀDĀ FORMĀTĀ programma gaida:
#   slikti:  input("Ievadi: ")
#   labi:    input("Ievadi svaru kilogramos (piem. 62.5): ")


# ============================================================
# 4. ARITMĒTISKĀS DARBĪBAS                             [S07]
# ============================================================
#   +   saskaitīšana        7 + 2  = 9
#   -   atņemšana           7 - 2  = 5
#   *   reizināšana         7 * 2  = 14
#   /   dalīšana            7 / 2  = 3.5    <- vienmēr float
#   //  veselā dalīšana     7 // 2 = 3      <- cik reizes ietilpst
#   %   atlikums            7 % 2  = 1      <- kas paliek pāri
#   **  kāpināšana          7 ** 2 = 49

# print(7 / 2, 7 // 2, 7 % 2)

# Darbību secība ir tā pati, kas matemātikā. Iekavas palīdz saprast:
# print(2 + 3 * 4)      # 14
# print((2 + 3) * 4)    # 20

# Atlikums ir daudz noderīgāks, nekā izskatās:
# print(10 % 2 == 0)    # vai skaitlis ir pāra?
# print(125 % 10)       # pēdējais cipars


# ============================================================
# 5. LOĢISKĀS IZTEIKSMES                               [S09]
# ============================================================
# Salīdzināšanas rezultāts vienmēr ir True vai False.
#
#   ==  vienāds ar          !=  nav vienāds
#   <   mazāks              <=  mazāks vai vienāds
#   >   lielāks             >=  lielāks vai vienāds
#
# UZMANĪBU:  =  piešķir vērtību
#            == salīdzina

# nosacijums = 5 < 3
# print(nosacijums)
# print(5 == 5.0)
# print("Anna" == "anna")   # False — lielie burti ir svarīgi

temperatura = 18
ir_silts = temperatura > 20
print(ir_silts)


# ============================================================
# 6. ZAROŠANĀS: if — else                              [S10]
# ============================================================
# Programma izvēlas, ko darīt, atkarībā no nosacījuma.
#
#   if nosacījums:
#       <- darbības, ja nosacījums ir True
#   else:
#       <- darbības, ja nosacījums ir False
#
# Atkāpe (4 atstarpes) NAV noformējums — tā pasaka Python, kas ietilpst
# iekšā. Ja atkāpe ir nepareiza, programma strādās nepareizi vai neies.

# temperatura = 12
# if temperatura > 20:
#     print("Silts")
# else:
#     print("Vēss")

# else daļa nav obligāta:
# if temperatura < 0:
#     print("Uzvelc cepuri!")


# ============================================================
# 7. VAIRĀKI NOSACĪJUMI: elif                          [S11]
# ============================================================
# elif = "citādi, ja". Pārbaudes notiek PĒC KĀRTAS un apstājas pie
# pirmās, kas ir True. Tāpēc secība ir svarīga.

if temperatura > 25:
    print("Karsts")
elif temperatura > 15:
    print("Silts")
elif temperatura > 5:
    print("Vēss")
else:
    print("Auksts")

if temperatura > 25:
    print("Karsts")
else:
    if temperatura > 15:
        print("Silts")
    else:
        if temperatura > 5:
            print("Vēss")
        else:
            print("Auksts")

# Salīdzini ar šo — kā atšķiras rezultāts un kāpēc?
# if temperatura > 25:
#     print("Karsts")
# if temperatura > 15:
#     print("Silts")

# Ligzdots nosacījums — nosacījums nosacījuma iekšā:
# if vecums >= 18:
#     if ir_skolens:
#         print("Pilngadīgs skolēns")
#     else:
#         print("Pilngadīgs")


# ============================================================
# 8. LOĢISKIE OPERATORI: and, or, not                  [S12]
# ============================================================
#   and  — abiem jāpiepildās       True and False  -> False
#   or   — pietiek ar vienu        True or  False  -> True
#   not  — pretējais               not True        -> False

# liest = False
# if temperatura > 15 and not liest:
#     print("Var iet ārā")

# Divi pieraksti, viens rezultāts:
# if vecums >= 13 and vecums <= 19:
#     print("Pusaudzis")
#
# if 13 <= vecums <= 19:
#     print("Pusaudzis")     # Python atļauj arī šo, īsāko pierakstu


# ============================================================
# 9. KODA STILS UN KOMENTĀRI                           [S13]
# ============================================================
# 1) katru priekšrakstu raksta jaunā rindā
# 2) loģiskās daļas atdala ar tukšu rindu
# 3) atkāpes parāda struktūru
# 4) izvairies no garām rindām
# 5) jēgpilni nosaukumi
# 6) komentāri skaidro, KĀPĒC, nevis atkārto to, ko kods jau pasaka
#
# Slikts komentārs:
#     vecums = vecums + 1   # pieskaita vienu
#
# Labs komentārs:
#     vecums = vecums + 1   # dzimšanas diena šogad jau ir bijusi
