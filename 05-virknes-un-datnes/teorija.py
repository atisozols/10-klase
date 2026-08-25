# ============================================================
# 05. BLOKS — SIMBOLU VIRKNES UN DATNES
# ============================================================
# Simbolu virkne (string) ir teksts. Tehniski tā ir simbolu
# virkne pēc kārtas — gandrīz tas pats, kas saraksts, tikai
# to nevar mainīt.
#
# Datne (file) ir vieta, kur dati paliek arī pēc tam, kad
# programma ir aizvērta.
# Komentārs  # ?  nozīmē: vispirms uzmini, ko rinda izvadīs, tikai tad palaid.
# ============================================================


# ============================================================
# 1. VIRKNE UN INDEKSI                                 [10-063]
# ============================================================
#   indekss:  0  1  2  3
#   virkne:   A  n  n  a

vards = "Programmesana"

# print(vards[0])        # P
# print(vards[-1])       # a
# print(len(vards))      # 13

# Kas notiks, ja mēģinām nomainīt vienu simbolu?
# vards[0] = "X"         # ?

# Var izveidot jaunu virkni:
# vards = "X" + vards[1:]


# ============================================================
# 2. SAGRIEŠANA                                        [10-064]
# ============================================================
# Tieši tāpat kā sarakstiem.

teksts = "DatuStrukturas"

# print(teksts[:4])      # Datu
# print(teksts[-5:])     # turas
# print(teksts[::2])     # DtSrkua
# print(teksts[::-1])    # sarutkurtSutaD

# Palindroma pārbaude vienā rindā:
# vards = "ratsibisitar"
# print(vards == vards[::-1])


# ============================================================
# 3. VIRKŅU METODES                                    [10-065]
# ============================================================
# Metodes ATGRIEŽ jaunu virkni. Sākotnējā nemainās!
#
#   .upper()        LIELIE BURTI
#   .lower()        mazie burti
#   .strip()        noņem atstarpes sākumā un beigās
#   .replace(a, b)  aizvieto visus a ar b
#   .capitalize()   Pirmais burts liels

# ievade = "   anna KALNINA  "
# print(ievade.strip())              # "anna KALNINA"
# print(ievade.strip().lower())      # "anna kalnina"
# print(ievade.strip().title())      # "Anna Kalnina"
#
# Pirms palaid: kas, tavuprāt, parādīsies šeit?
# print(ievade)                      # ?

# Salīdzinot lietotāja ievadi, gandrīz vienmēr vajag abus:
# if ievade.strip().lower() == "ja":
#     print("Apstiprinats")


# ============================================================
# 4. MEKLĒŠANA VIRKNĒ                                  [10-066]
# ============================================================
# epasts = "anna@skola.lv"
# print("@" in epasts)               # True
# print(epasts.find("@"))            # 4   — pozīcija
# print(epasts.find("#"))            # -1  — nav atrasts (nemet kļūdu!)
# print(epasts.count("a"))           # 3
# print(epasts.endswith(".lv"))      # True
# print(epasts.startswith("anna"))   # True

# find() atgriež -1, ja nav atrasts. index() met kļūdu.


# ============================================================
# 5. split UN join                                     [10-068]
# ============================================================
# split() sadala virkni sarakstā, join() saliek atpakaļ.

# teikums = "tukuma raina valsts gimnazija"
# vardi = teikums.split()            # pa atstarpēm
# print(vardi)                       # ['tukuma', 'raina', 'valsts', 'gimnazija']
# print(len(vardi))                  # 4

# skaitli_teksta = "12,4,23,9,31"
# dalas = skaitli_teksta.split(",")  # ['12', '4', '23', '9', '31']

# UZMANĪBU: elementi joprojām ir TEKSTS. Lai rēķinātu, jāpārveido:
# skaitli = []
# for dala in dalas:
#     skaitli.append(int(dala))
# print(sum(skaitli))                # 79

# join() darbojas otrādi:
# print(" — ".join(["Anna", "Roberts", "Elza"]))


# ============================================================
# 6. CIKLS PA VIRKNI                                   [10-069]
# ============================================================
# for simbols in "Anna":
#     print(simbols)

# Jaunas virknes veidošana:
def bez_patskaniem(teksts):
    patskani = "aeiouāēīōū"
    rezultats = ""
    for simbols in teksts:
        if simbols.lower() not in patskani:
            rezultats += simbols
    return rezultats


# print(bez_patskaniem("Programmesana"))

# Burtu biežums — tas pats paraugs, ko 04. blokā ar sarakstu:
def burtu_biezums(teksts):
    biezums = {}
    for simbols in teksts:
        if simbols in biezums:
            biezums[simbols] += 1
        else:
            biezums[simbols] = 1
    return biezums


# print(burtu_biezums("programma"))


# ============================================================
# 7. FORMATĒTA IZVADE                                  [10-070]
# ============================================================
#   {vertiba:.2f}    divi cipari aiz komata
#   {vertiba:>10}    izlīdzina pa labi, platums 10
#   {vertiba:<10}    izlīdzina pa kreisi
#   {vertiba:^10}    centrē

# preces = [("Piens", 1.09), ("Maize", 2.45), ("Sviests", 4.20)]
# for nosaukums, cena in preces:
#     print(f"{nosaukums:<12}{cena:>8.2f}")

# Rezultāts:
# Piens           1.09
# Maize           2.45
# Sviests         4.20


# ============================================================
# 8. DATNES LASĪŠANA                                   [10-071]
# ============================================================
# with open(...) pats aizver datni, arī tad, ja notiek kļūda.
# encoding="utf-8" vajadzīgs, lai garumzīmes nesabojātos.

# with open("dati.txt", "r", encoding="utf-8") as datne:
#     saturs = datne.read()          # viss kā viena virkne
# print(saturs)

# Pa rindām — biežākais veids:
# with open("dati.txt", "r", encoding="utf-8") as datne:
#     for rinda in datne:
#         print(rinda.strip())       # strip() noņem rindas beigu \n

# Visas rindas sarakstā:
# with open("dati.txt", "r", encoding="utf-8") as datne:
#     rindas = datne.readlines()
# print(len(rindas))


# ============================================================
# 9. DATNES RAKSTĪŠANA                                 [10-072]
# ============================================================
#   "r"  lasīšana (noklusējums)
#   "w"  rakstīšana — DZĒŠ visu iepriekšējo saturu!
#   "a"  papildināšana — pievieno beigās

# with open("rezultats.txt", "w", encoding="utf-8") as datne:
#     datne.write("Pirma rinda\n")
#     datne.write("Otra rinda\n")

# with open("rezultats.txt", "a", encoding="utf-8") as datne:
#     datne.write("Pievienota rinda\n")

# write() nepieliek rindas beigas pats — "\n" jāraksta pašam.


# ============================================================
# 10. CSV DATNES                                       [10-073]
# ============================================================
# CSV = Comma Separated Values. Parasta teksta datne, kurā
# katra rinda ir ieraksts, bet lauki atdalīti ar komatu.
#
#   vards,atzime
#   Anna,8
#   Roberts,6
#
# Šo pašu datni var atvērt gan koda redaktorā, gan izklājlapā.

# with open("skoleni.csv", "r", encoding="utf-8") as datne:
#     rindas = datne.readlines()
#
# galvene = rindas[0].strip().split(",")     # ['vards', 'atzime']
# print(galvene)
#
# for rinda in rindas[1:]:                   # [1:] izlaiž galveni
#     lauki = rinda.strip().split(",")
#     vards = lauki[0]
#     atzime = int(lauki[1])                 # jāpārveido!
#     print(f"{vards}: {atzime}")

# Vārdnīcu saraksts — ērtākais veids apstrādei:
# skoleni = []
# for rinda in rindas[1:]:
#     lauki = rinda.strip().split(",")
#     skoleni.append({"vards": lauki[0], "atzime": int(lauki[1])})
# print(skoleni[0]["vards"])

# Rakstīšana CSV formātā:
# with open("rezultats.csv", "w", encoding="utf-8") as datne:
#     datne.write("vards,atzime\n")
#     for skolens in skoleni:
#         datne.write(f"{skolens['vards']},{skolens['atzime']}\n")


# ============================================================
# 11. TRŪKSTOŠI DATI                                   [10-075]
# ============================================================
# CSV datnē tukšs lauks izskatās šādi:  Anna,,9
# int("") met kļūdu, tāpēc vispirms jāpārbauda.

def ir_tukss(vertiba):
    return vertiba.strip() == ""


# lauki = "Anna,,9".split(",")
# if ir_tukss(lauki[1]):
#     print("Trukst atzimes")
