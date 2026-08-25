# ============================================================
# 03. BLOKS — FUNKCIJAS, KODA STILS UN SPECIFIKĀCIJA
# ============================================================
# Funkcija ir koda gabals, kuram ir nosaukums un kuru var izsaukt
# tik reižu, cik vajag. Tā palīdz:
#   - nerakstīt vienu un to pašu kodu vairākas reizes;
#   - sadalīt programmu mazākos, saprotamākos gabalos;
#   - pārbaudīt katru gabalu atsevišķi.
# Komentārs  # ?  nozīmē: vispirms uzmini, ko rinda izvadīs, tikai tad palaid.
# ============================================================


# ============================================================
# 1. DEFINĒŠANA UN IZSAUKŠANA                          [10-029]
# ============================================================
#   def nosaukums():
#       darbības
#
# Definīcija tikai PASAKA, ko funkcija dara. Nekas nenotiek,
# kamēr funkciju neizsauc. Un definīcijai jābūt PIRMS izsaukuma.

def sasveicinies():
    print("Sveiks!")


# sasveicinies()
# sasveicinies()
# sasveicinies()

# Bez izsaukuma programma neizvada neko:
# def sasveicinies():
#     print("Sveiks!")
# (te nekas nenotiek)


# ============================================================
# 2. PARAMETRI                                         [10-030]
# ============================================================
# Parametrs ir mainīgais, kas vērtību saņem izsaukuma brīdī.
# Tā viena funkcija var darīt vienu un to pašu ar dažādiem datiem.

def sveiciens(vards):
    print(f"Sveiks, {vards}!")


def atdalitajs(simbols, garums):
    print(simbols * garums)


# sveiciens("Anna")
# sveiciens("Roberts")
# atdalitajs("-", 30)
# atdalitajs("=", 10)

# Vārdu lietojums:
#   parametrs — nosaukums funkcijas definīcijā   (vards)
#   arguments — vērtība izsaukuma brīdī          ("Anna")


# ============================================================
# 3. return UN print NAV VIENS UN TAS PATS             [10-031]
# ============================================================
# print   parāda vērtību uz ekrāna un pazūd.
# return  atdod vērtību atpakaļ, un to var glabāt un lietot tālāk.

def izvada_summu(a, b):
    print(a + b)


def atgriez_summu(a, b):
    return a + b


# izvada_summu(4, 5)          # ekrānā parādās 9
# x = izvada_summu(4, 5)      # kāda vērtība nonāk x?
# print(x)                    # ?

# y = atgriez_summu(4, 5)     # ekrānā neparādās nekas
# print(y * 2)                # 18 — ar atgriezto vērtību var rēķināt

# return arī BEIDZ funkciju. Kods aiz tā neizpildās:
# def parbaude(n):
#     if n < 0:
#         return "Negativs"
#     return "Pozitivs vai nulle"
#     print("Vai si rinda izpildisies?")     # ?

# Funkcija, kas atgriež True/False, lieliski der if iekšā:
def ir_para(n):
    return n % 2 == 0


# if ir_para(10):
#     print("Para skaitlis")


# ============================================================
# 4. NOKLUSĒJUMA VĒRTĪBAS                              [10-032]
# ============================================================
# Ja parametram ir noklusējuma vērtība, to izsaukumā var nenorādīt.
# Parametri ar noklusējuma vērtību jāliek PĒDĒJIE.

def cena_ar_pvn(cena, likme=0.21):
    return cena * (1 + likme)


# print(cena_ar_pvn(100))         # 121.0  — lieto noklusējuma likmi
# print(cena_ar_pvn(100, 0.12))   # 112.0  — likme norādīta

# Šitā nedrīkst — kļūda jau definīcijas brīdī:
# def slikti(likme=0.21, cena):
#     ...


# ============================================================
# 5. UZDEVUMA SADALĪŠANA FUNKCIJĀS                     [10-034]
# ============================================================
# Īkšķa likums: VIENA funkcija — VIENS darbs.
# Ja funkcijas nosaukumā gribas ielikt vārdu "un", tā dara par daudz.
#
# Nosaukums ir darbības vārds:
#   aprekina_laukumu()   nevis   laukums()
#   nolasa_datus()       nevis   dati()
#
# Slikti — viss vienā gabalā:
# def apstrada():
#     vards = input("Vards: ")
#     vecums = int(input("Vecums: "))
#     if vecums >= 18:
#         print(f"{vards} ir pilngadigs")
#     else:
#         print(f"{vards} ir nepilngadigs")

# Labāk — katrs solis atsevišķi:
def nolasa_vecumu():
    return int(input("Ievadi vecumu: "))


def ir_pilngadigs(vecums):
    return vecums >= 18


def izvada_rezultatu(vards, pilngadigs):
    if pilngadigs:
        print(f"{vards} ir pilngadigs")
    else:
        print(f"{vards} ir nepilngadigs")


# Galvenā daļa tagad lasās kā uzdevuma apraksts:
# vards = input("Ievadi vardu: ")
# vecums = nolasa_vecumu()
# izvada_rezultatu(vards, ir_pilngadigs(vecums))


# ============================================================
# 6. MAINĪGĀ DARBĪBAS APGABALS                         [10-035]
# ============================================================
# Funkcijā izveidots mainīgais eksistē TIKAI funkcijas iekšpusē.

def skaitit():
    rezultats = 42       # lokāls mainīgais
    return rezultats


# print(skaitit())
# print(rezultats)       # kļūda: rezultats ārpusē neeksistē

# Funkcija var nolasīt globālu mainīgo, bet tā darīt nevajag —
# tad funkcija strādā tikai ar konkrētu nosaukumu ārpusē un to
# nevar izmantot citur:
PVN = 0.21

# Slikti:
# def slikta_cena(cena):
#     return cena * (1 + PVN)

# Labi — visu, kas vajadzīgs, funkcija saņem kā parametru:
# def laba_cena(cena, likme):
#     return cena * (1 + likme)

# Divās funkcijās var būt vienāda nosaukuma lokālie mainīgie —
# tie viens otru netraucē.


# ============================================================
# 7. IEBŪVĒTĀS FUNKCIJAS UN DOKUMENTĀCIJA              [10-036]
# ============================================================
# Daudz kas jau ir uzrakstīts:
#   len(x)        garums
#   max(a, b)     lielākais
#   min(a, b)     mazākais
#   sum(saraksts) summa
#   abs(x)        absolūtā vērtība
#   round(x, n)   noapaļošana
#
# Dokumentācija: https://docs.python.org/3/library/functions.html

# print(round(3.14159, 2))    # 3.14
# print(abs(-7))              # 7
# print(max(3, 9, 2))         # 9

# Moduļi — papildu funkciju komplekti, kas jāpievieno ar import:
# import random
# print(random.randint(1, 6))

# import math
# print(math.ceil(4.1))       # 5 — noapaļo uz augšu


# ============================================================
# 8. KODA STILS UN FUNKCIJAS APRAKSTS                  [10-037]
# ============================================================
# Funkcijas pirmajā rindā var ielikt aprakstu (docstring).
# Tas nav komentārs — to var izlasīt arī programma.

def trijstura_laukums(pamats, augstums):
    """Atgriež trijstūra laukumu pēc pamata un augstuma."""
    return pamats * augstums / 2


# print(trijstura_laukums(6, 4))
# print(trijstura_laukums.__doc__)

# Komentārs skaidro KĀPĒC, nevis atkārto kodu:
#   slikti:  return cena * 1.21   # reizina ar 1.21
#   labi:    return cena * 1.21   # 21% PVN, likme no 2011. gada
