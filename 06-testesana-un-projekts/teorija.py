# ============================================================
# 06. BLOKS — TESTĒŠANA UN ATKĻŪDOŠANA
# ============================================================
# Programmētājs lielāko daļu laika nepavada, rakstot jaunu kodu.
# Lielāko daļu laika viņš meklē, kāpēc jau uzrakstītais nestrādā.
# ============================================================


# ============================================================
# 1. TRĪS KĻŪDU VEIDI                                  [10-079]
# ============================================================
# SINTAKSES kļūda — programma nemaz nepalaižas.
#   Interpretators nesaprot, kas tur rakstīts.
#
#   if x > 5          <- trūkst kola
#       print(x)
#
# IZPILDLAIKA kļūda (runtime) — programma palaižas, bet avarē.
#   Sintakse ir pareiza, bet darbība nav iespējama.
#
#   skaitlis = int("abc")        <- ValueError
#   print(saraksts[10])          <- IndexError, ja tik elementu nav
#   print(10 / 0)                <- ZeroDivisionError
#
# LOĢISKĀ kļūda — programma strādā līdz galam, bet atbilde ir nepareiza.
#   Neviens par to nepaziņo. Tāpēc tā ir bīstamākā.
#
#   videjais = summa / (len(skaitli) - 1)     <- dala ar nepareizu skaitli


# ============================================================
# 2. KĻŪDAS PAZIŅOJUMA LASĪŠANA                        [10-080]
# ============================================================
# Traceback (most recent call last):
#   File "programma.py", line 7, in <module>     <- KUR
#     vecums = int(ievade)
# ValueError: invalid literal for int() with base 10: 'abc'
# ^^^^^^^^^^ KAS
#
# Lasīšanas kārtība:
#   1) pēdējā rinda — kāda tipa kļūda un ko interpretators mēģināja darīt;
#   2) rindas virs tās — kurā failā un kurā rindā tas notika.
#
# Biežākie tipi:
#   NameError       lietots mainīgais, kas nav izveidots (vai pārrakstīšanās nosaukumā)
#   TypeError       darbība ar nesaderīgiem tipiem, piem. "5" + 5
#   ValueError      pareizs tips, nepareiza vērtība, piem. int("abc")
#   IndexError      indekss ārpus saraksta robežām
#   KeyError        vārdnīcā nav tādas atslēgas


# ============================================================
# 3. ATKĻŪDOŠANA                                       [10-081]
# ============================================================
# Divi veidi uzzināt, kas notiek programmas iekšienē:
#
# 1) print — ātrs un vienkāršs
# 2) atkļūdotājs (debugger) — pārtraukumpunkts, izpilde pa soļiem,
#    mainīgo vērtību skats
#
# print der, kad zini, kur skatīties. Atkļūdotājs der, kad nezini.

def videjais(skaitli):
    summa = 0
    for skaitlis in skaitli:
        summa += skaitlis
        # print(f"pec {skaitlis}: summa = {summa}")   <- pagaidu izsekošana
    return summa / len(skaitli)


# print(videjais([4, 8, 6]))

# Pagaidu print izsaukumi pēc atkļūdošanas ir JĀNOŅEM.


# ============================================================
# 4. LOĢISKĀS KĻŪDAS MEKLĒŠANA                         [10-082]
# ============================================================
# Paņēmiens: sadali programmu daļās un pārbaudi katru atsevišķi.
# Ja funkcija ar zināmiem datiem atgriež pareizo atbildi, kļūda
# nav tajā.

# Šī funkcija izskatās pareiza, bet nekad neizvada "Karsts":
# def apraksts(temperatura):
#     if temperatura > 15:
#         return "Silts"
#     elif temperatura > 25:      <- šeit nekad nenonāk, jo 26 > 15 jau bija patiess
#         return "Karsts"
#     else:
#         return "Auksts"

# Pareizi — no šaurākā nosacījuma uz plašāko:
def apraksts(temperatura):
    if temperatura > 25:
        return "Karsts"
    elif temperatura > 15:
        return "Silts"
    else:
        return "Auksts"


# print(apraksts(30), apraksts(20), apraksts(5))


# ============================================================
# 5. TESTA PIEMĒRI                                     [10-083]
# ============================================================
# Testēt ar VISĀM iespējamām ievadēm nav iespējams. Tāpēc izvēlas
# trīs veidu testus:
#
#   1) pareiza ievade ar zināmu atbildi     apraksts(30)  ->  "Karsts"
#   2) nepareiza ievade                      apraksts("a") ->  kļūda?
#   3) robežgadījums                         apraksts(25)  ->  "Silts", ne "Karsts"
#
# Testa plāns ir tabula:
#
# | Nr | Ievade | Sagaidāmais | Faktiskais | OK? |
# |----|--------|-------------|------------|-----|
# | 1  | 30     | Karsts      | Karsts     | jā  |
# | 2  | 25     | Silts       | Silts      | jā  |
# | 3  | 26     | Karsts      | Karsts     | jā  |

def parbaudi(funkcija, ievade, sagaidamais):
    faktiskais = funkcija(ievade)
    if faktiskais == sagaidamais:
        return f"OK   {ievade} -> {faktiskais}"
    return f"NAV  {ievade} -> {faktiskais}, sagaidits {sagaidamais}"


# print(parbaudi(apraksts, 30, "Karsts"))
# print(parbaudi(apraksts, 25, "Silts"))
# print(parbaudi(apraksts, 10, "Karsts"))


# ============================================================
# 6. ROBEŽGADĪJUMI                                     [10-084]
# ============================================================
# Robeža ir vieta, kur mainās programmas uzvedība. Tieši tur
# rodas visvairāk kļūdu.
#
# "no 7 līdz 18 gadiem" — jāpārbauda 6, 7, 18 un 19.
#
# Citi tipiskie robežgadījumi:
#   - tukša ievade                ""
#   - nulle                       0
#   - negatīva vērtība            -1
#   - tukšs saraksts              []
#   - viens elements sarakstā     [5]
#   - ļoti garš teksts

def biletes_cena(vecums):
    if vecums <= 6:
        return 0.0
    if vecums <= 18:
        return 3.5
    return 6.0


# Robežu testi:
# for vecums in [6, 7, 18, 19]:
#     print(vecums, biletes_cena(vecums))

# Tukšs saraksts ir klasiska lamata:
# print(videjais([]))     # ZeroDivisionError
