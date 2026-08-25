# ============================================================
# 04. BLOKS — SARAKSTI UN VĀRDNĪCAS
# ============================================================
# Līdz šim viens mainīgais glabāja vienu vērtību. Tagad viens
# mainīgais glabās daudzas.
#
#   saraksts (list)   — vērtības pēc kārtas, piekļuve pēc INDEKSA
#   vārdnīca (dict)   — vērtības pēc nosaukuma, piekļuve pēc ATSLĒGAS
# Komentārs  # ?  nozīmē: vispirms uzmini, ko rinda izvadīs, tikai tad palaid.
# ============================================================


# ============================================================
# 1. SARAKSTS UN INDEKSI                               [10-045]
# ============================================================
#   indekss:    0    1    2    3    4
#   saraksts: [ 4,   8,  15,  16,  23 ]
#   no beigām: -5   -4   -3   -2   -1

skaitli = [4, 8, 15, 16, 23]
vardi = ["Anna", "Roberts", "Elza"]

# print(skaitli[0])       # 4   — pirmais
# print(skaitli[4])       # 23  — piektais
# print(skaitli[-1])      # 23  — pēdējais
# print(skaitli[-2])      # 16  — priekšpēdējais
# print(len(skaitli))     # 5   — cik elementu

# Pēdējā elementa indekss ir len - 1. Kas notiks šeit?
# print(skaitli[len(skaitli)])     # ?


# ============================================================
# 2. SARAKSTA IZMAIŅAS                                 [10-046]
# ============================================================
# s.append(x)     pievieno beigās
# s.insert(i, x)  ievieto pozīcijā i
# s.remove(x)     izņem PIRMO elementu ar vērtību x
# s.pop()         izņem un atgriež pēdējo
# s.pop(i)        izņem un atgriež elementu pozīcijā i

# s = [1, 3, 7]
# s.append(11)          # [1, 3, 7, 11]
# s.insert(1, 5)        # [1, 5, 3, 7, 11]
# s.remove(3)           # [1, 5, 7, 11]
# pedejais = s.pop()    # [1, 5, 7],  pedejais = 11
# print(s, pedejais)

# UZMANĪBU: remove() met kļūdu, ja tādas vērtības nav.
# Tāpēc vispirms pārbauda:
# if 3 in s:
#     s.remove(3)

# Tukšs saraksts un tā aizpildīšana ciklā — ļoti biežs paraugs:
# kvadrati = []
# for i in range(1, 11):
#     kvadrati.append(i * i)
# print(kvadrati)


# ============================================================
# 3. SAGRIEŠANA (SLICING)                              [10-047]
# ============================================================
#   s[sakums:beigas]        beigas NEIETILPST
#   s[:3]                   pirmie trīs
#   s[2:]                   no indeksa 2 līdz beigām
#   s[::2]                  katrs otrais
#   s[::-1]                 apgriezts

# s = [1, 3, 7, 2, 8, 2, 7, 2]
# print(s[2:5])      # [7, 2, 8]      indeksi 2, 3, 4
# print(s[:3])       # [1, 3, 7]
# print(s[4:])       # [8, 2, 7, 2]
# print(s[-3:])      # [2, 7, 2]      pēdējie trīs
# print(s[::2])      # [1, 7, 8, 7]
# print(s[::-1])     # [2, 7, 2, 8, 2, 7, 3, 1]

# Sagriešana veido JAUNU sarakstu — sākotnējais nemainās.


# ============================================================
# 4. CIKLS PA SARAKSTU                                 [10-048]
# ============================================================
# Divi veidi. Pirmais ir lasāmāks, otrais vajadzīgs, kad
# nepieciešams pats indekss.

# for skaitlis in skaitli:
#     print(skaitlis)

# for i in range(len(skaitli)):
#     print(f"{i}: {skaitli[i]}")

# Ja vajag abus, ir enumerate:
# for i, skaitlis in enumerate(skaitli):
#     print(f"{i}: {skaitlis}")

# Jauna saraksta veidošana no vecā:
# dubulti = []
# for skaitlis in skaitli:
#     dubulti.append(skaitlis * 2)
# print(dubulti)


# ============================================================
# 5. MEKLĒŠANA                                         [10-050]
# ============================================================
# print(15 in skaitli)          # True
# print(skaitli.index(15))      # 2  — bet met kļūdu, ja nav!

# Drošāk ar ciklu, jo var atgriezt savu vērtību, ja nav atrasts:
def atrast(saraksts, vertiba):
    for i in range(len(saraksts)):
        if saraksts[i] == vertiba:
            return i        # atradām — vairāk meklēt nav jēgas
    return -1               # cauri visam, nav atrasts


# print(atrast(skaitli, 16))    # 3
# print(atrast(skaitli, 99))    # -1

# Sliktākajā gadījumā jāapskata visi n elementi.


# ============================================================
# 6. PAMATALGORITMI                                    [10-051]
# ============================================================
# Iebūvētie:
# print(sum(skaitli), min(skaitli), max(skaitli), len(skaitli))
# print(sum(skaitli) / len(skaitli))     # vidējais

# Tas pats ar ciklu — jāprot arī tā, jo ne visur būs gatava funkcija:
def lielakais(saraksts):
    rezultats = saraksts[0]        # sākumvērtība — PIRMAIS elements,
    for vertiba in saraksts:       # nevis 0! Citādi negatīvi skaitļi
        if vertiba > rezultats:    # dotu nepareizu atbildi.
            rezultats = vertiba
    return rezultats


# print(lielakais(skaitli))
# print(lielakais([-5, -2, -9]))    # -2


# ============================================================
# 7. KĀRTOŠANA                                         [10-052]
# ============================================================
# s.sort()      maina PAŠU sarakstu, neatgriež neko
# sorted(s)     atgriež JAUNU sakārtotu sarakstu, veco neaiztiek

# s = [5, 2, 9, 1]
# jauns = sorted(s)
# print(s, jauns)          # [5, 2, 9, 1] [1, 2, 5, 9]
# s.sort()
# print(s)                 # [1, 2, 5, 9]
# s.sort(reverse=True)
# print(s)                 # [9, 5, 2, 1]

# Bieža kļūda. Kāda vērtība pēc šīs rindas ir s?
# s = s.sort()
# print(s)                 # ?


# ============================================================
# 8. SARAKSTS SARAKSTĀ                                 [10-054]
# ============================================================
# Tabulas veida dati: katrs elements pats ir saraksts.

tabula = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

# print(tabula[1])         # [4, 5, 6]   — otrā rinda
# print(tabula[1][2])      # 6           — otrās rindas trešais elements

# for rinda in tabula:
#     for vertiba in rinda:
#         print(vertiba, end=" ")
#     print()


# ============================================================
# 9. VĀRDNĪCA                                          [10-055]
# ============================================================
# Sarakstā meklē pēc indeksa, vārdnīcā — pēc atslēgas.

atzimes = {"Anna": 8, "Roberts": 6, "Elza": 9}

# print(atzimes["Anna"])           # 8
# print(atzimes["Kaspars"])        # ?   tādas atslēgas vārdnīcā nav

# get() ir drošāks — atgriež None vai doto noklusējuma vērtību:
# print(atzimes.get("Kaspars"))            # None
# print(atzimes.get("Kaspars", "nav"))     # nav

# Vērtība var būt jebkas, arī saraksts:
zurnals = {
    "Anna": [8, 9, 7],
    "Roberts": [6, 5, 8],
}
# print(zurnals["Anna"])
# print(sum(zurnals["Anna"]) / len(zurnals["Anna"]))


# ============================================================
# 10. VĀRDNĪCAS IZMAIŅAS                               [10-056]
# ============================================================
# atzimes["Kaspars"] = 7      # pievieno jaunu
# atzimes["Anna"] = 10        # nomaina esošu — vecā vērtība pazūd
# del atzimes["Roberts"]      # dzēš

# Pirms dzēšanas jāpārbauda:
# if "Roberts" in atzimes:
#     del atzimes["Roberts"]

# Atslēgas ir unikālas — divas vienādas atslēgas nevar būt.


# ============================================================
# 11. CIKLS PA VĀRDNĪCU                                [10-057]
# ============================================================
# Cikls pa vārdnīcu iet pa ATSLĒGĀM:
# for vards in atzimes:
#     print(f"{vards}: {atzimes[vards]}")

# Ērtāk uzreiz abus:
# for vards, atzime in atzimes.items():
#     print(f"{vards}: {atzime}")

# Tikai vērtības:
# print(sum(atzimes.values()) / len(atzimes))

# Atslēga ar lielāko vērtību:
# labakais = ""
# for vards, atzime in atzimes.items():
#     if labakais == "" or atzime > atzimes[labakais]:
#         labakais = vards
# print(labakais)


# ============================================================
# 12. SKAITĪŠANA AR VĀRDNĪCU                           [10-058]
# ============================================================
# Klasiskais paraugs: cik reižu katra vērtība parādās.

def saskaitit(saraksts):
    biezums = {}
    for vertiba in saraksts:
        if vertiba in biezums:
            biezums[vertiba] += 1
        else:
            biezums[vertiba] = 1
    return biezums


# print(saskaitit([1, 3, 1, 7, 3, 1]))     # {1: 3, 3: 2, 7: 1}
# print(saskaitit("programmesana"))        # burtu biežums

# Ar sarakstu to pašu varētu izdarīt, bet katrai vērtībai vajadzētu
# meklēt cauri visam sarakstam — daudz lēnāk.
