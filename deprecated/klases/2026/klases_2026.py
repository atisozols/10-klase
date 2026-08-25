# https://cscircles.cemc.uwaterloo.ca/visualize
# ============================================================
# KLASES 2026
# ============================================================
# Klase ir veids, kā aprakstīt objekta tipu.
# Objekts ir konkrēts šī tipa piemērs ar savām vērtībām.
#
# Klases palīdz:
# - savākt kopā datus un darbības, kas ar tiem strādā;
# - izveidot vairākus objektus, kas dalās ar vienu uzbūvi;
# - veidot programmu, kas ir vieglāk paplašināma un saprotama.
#
# Salīdzinājumam:
# - saraksts glabā vairākas vērtības pa indeksiem;
# - vārdnīca glabā atslēga: vērtība pārus;
# - klase apraksta objektu ar atribūtiem un metodēm.
#
# Vispārīgā forma:

# class Nosaukums:
#     def __init__(self, parametrs1, parametrs2):
#         self.atribuuts1 = parametrs1
#         self.atribuuts2 = parametrs2

#     def metode(self):
#         return self.atribuuts1
#
# Svarīgi:
# 1) __init__ ir konstruktors — izpildās, kad veido jaunu objektu;
# 2) self ir pats objekts — bez tā metode nezina, ar kuru objektu strādā;
# 3) atribūti tiek glabāti objektā ar self.nosaukums = vertiba;
# 4) metodes ir funkcijas, kas strādā ar objekta datiem.


# ============================================================
# 1. PAMATI
# ============================================================




class Dziesma:
    def __init__(self, n, i, ilg):
        self.nosaukums = n
        self.izpilditajs = i
        self.ilgums = ilg

    def apraksts(self):
        return f"{self.izpilditajs} - {self.nosaukums} ({self.ilgums}s)"


# Piemēri:
# d = Dziesma("Starp divām saulēm", "Prāta Vētra", 415)
# d = Dziesma()
# d.nosaukums = "Starp divām saulēm"
# d.izpilditajs = "Prāta vētra"
# d.ilgums = 123
# print(d.nosaukums)       # Saule
# print(d.izpilditajs)     # Prāta Vētra
# print(d.apraksts())      # Prāta Vētra - Saule (215s)


# ============================================================
# 2. VAIRĀKI OBJEKTI NO VIENAS KLASES
# ============================================================
# Klase ir kā "plāns" vai "veidne".
# Objekts ir konkrēts "īpašums", kas izveidots pēc šī plāna.
# Katram objektam ir savi atribūti.

# d1 = Dziesma("Saule", "Prāta Vētra", 215)
# d2 = Dziesma("Dzimtene", "Pērkons", 180)
# print(d1.nosaukums, d1.ilgums)    # Saule 215
# print(d2.nosaukums, d2.ilgums)    # Dzimtene 180
# print(d1.apraksts())
# print(d2.apraksts())


# ============================================================
# 3. ATRIBŪTI UN METODES
# ============================================================

class Taisnsturis:
    def __init__(self, garums, platums):
        self.garums = garums
        self.platums = platums

    def laukums(self):
        return self.garums * self.platums

    def perimetrs(self):
        return 2 * (self.garums + self.platums)

    def ir_kvadrats(self):
        return self.garums == self.platums


# t = Taisnsturis(5, 3)
# print(t.garums)
# print(t.laukums())       # 15
# print(t.perimetrs())     # 16
# print(t.ir_kvadrats())   # False

# k = Taisnsturis(4, 4)
# print(k.ir_kvadrats())   # True
# print(k.laukums())


# ============================================================
# 4. KLASE PRET VĀRDNĪCU
# ============================================================
# Vārdnīcā:
# skolens = {"vards": "Anna", "vecums": 16, "atzime": 8}
# print(skolens["vards"])
#
# Klasē:
# class Skolens:
#     def __init__(self, vards, vecums, atzime):
#         self.vards = vards
#         self.vecums = vecums
#         self.atzime = atzime

# anna = Skolens("Anna", 16, 8)
# print(anna.vards)
#
# Abi strādā — bet klase dod:
# 1) skaidru struktūru (vienmēr tie paši lauki);
# 2) metodes, kas strādā ar objekta datiem;
# 3) iespēju pārbaudīt un mainīt datus caur metodēm.


# ============================================================
# 5. DAŽI PARAUGI
# ============================================================

class Skolens:
    def __init__(self, v, k):
        self.vards = v
        self.klase = k
        self.atzimes = []

    def pievienot_atzimi(self, atzime):
        self.atzimes.append(atzime)

    def videja(self):
        if len(self.atzimes) == 0:
            return 0
        return sum(self.atzimes) / len(self.atzimes)

    def apraksts(self):
        return f"{self.vards} ({self.klase}. klase), vidējā: {self.videja():.1f}"


# a = Skolens("Anna", 10)
# a.pievienot_atzimi(8)
# a.pievienot_atzimi(9)
# a.pievienot_atzimi(7)
# print(a.videja())         # 8.0
# print(a.apraksts())       # Anna (10. klase), vidējā: 8.0

# j = Skolens("Jānis", 8)
# print(j.vards)
# j.pievienot_atzimi(7)
# j.pievienot_atzimi(4)
# j.pievienot_atzimi(5)
# print(j.atzimes)
# print(j.apraksts())




class Konts:
    def __init__(self, ipasnieks, atlikums=0):
        self.ipasnieks = ipasnieks
        self.atlikums = atlikums

    def iemaksat(self, summa):
        self.atlikums += summa

    def iznemt(self, summa):
        if summa > self.atlikums:
            return False
        self.atlikums -= summa
        return True


# k = Konts("Anna")
# k.iemaksat(50)
# print(k.atlikums)        # 150
# print(k.iznemt(200))     # False
# print(k.iznemt(80))      # True
# print(k.atlikums)        # 70


class Punkts:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def attalums_lidz(self, cits):
        dx = self.x - cits.x
        dy = self.y - cits.y
        return (dx * dx + dy * dy) ** 0.5


p1 = Punkts(0, 0)
p2 = Punkts(3, 4)
# print(p1.attalums_lidz(p2))   # 5.0


# ============================================================
# 6. BIEŽĀKĀS KĻŪDAS
# ============================================================
# 1) Aizmirst self pirmajā parametrā metodēm.
# 2) Aizmirst self. pirms atribūta — tad top vietējais mainīgais,
#    kas pazūd, kad metode beidzas.
# 3) Pievienot atribūtu tieši klasē (ārpus __init__) — tad visi
#    objekti dalās ar vienu un to pašu vērtību.
# 4) Sajaukt klasi (plāns) ar objektu (konkrēts piemērs).
# 5) Mēģināt izsaukt metodi bez iekavām: t.laukums nevis t.laukums().


# ============================================================
# 7. PADOMS RISINOT UZDEVUMUS
# ============================================================
# Katrā uzdevumā mēģini:
# 1) uzrakstīt klasi ar __init__ un vajadzīgajām metodēm,
# 2) izveidot 2-3 objektus un pārbaudīt metodes,
# 3) tikai pēc tam saistīt ar input(), ja tas ir vajadzīgs.
#
# Zemāk daudzām klasēm ir pass.
# Tas ir vietturis: programma palaidīsies, bet loģika vēl jāuzraksta.


# ============================================================
# 8. UZDEVUMI — PAMATI
# ============================================================

# class Gramata:
#     def __init__(self, virsraksts, autors, lapas):
#         self.virsraksts = virsraksts
#         self.autors = autors
#         self.lapas = lapas

#     def apraksts(self):
#         return f"{self.virsraksts} - {self.autors} ({self.lapas} lpp.)"
    
# g = Gramata("Baltā grāmata", "Rainis", 240)
# print(g.apraksts())  # "Baltā grāmata - Rainis (240 lpp.)"


class Sunuks:
    def __init__(self, vards, vecums):
        self.vards = vards
        self.vecums = vecums

    def ir_jauns(self):
        return self.vecums < 2

    def dzimsanas_diena(self):
        self.vecums += 1
        return self.vecums
    
# s = Sunuks("Kaupo", 1)
# s.dzimsanas_diena()
# print(s.vecums)
# print(s.ir_jauns())

class Aplis:
    def __init__(self, r):
        self.radiuss = r

    def laukums(self):
        return self.radiuss * self.radiuss * 3.14159

    def apkartmers(self):
        return 2 * 3.14159 * self.radiuss

# a1 = Aplis(5)
# print(a1.radiuss)
# print(a1.laukums())
# print(a1.apkartmers())


# ============================================================
# 9. UZDEVUMI — PIEMĒROJUMI
# ============================================================

class IepirkumuGrozs:
    def __init__(self):
        self.preces = {}

    def pievienot(self, nosaukums, cena):
        self.preces[nosaukums] = cena

    def kopsumma(self):
        summa = 0
        for key, value in self.preces.items():
            summa += value
        
        return summa
    # Atribūts: preces (vārdnīca {nosaukums: cena}).
    # pievienot(nosaukums, cena) — pievieno preci.
    # iznemt(nosaukums) — noņem preci, ja tāda ir.
    # kopsumma() — atgriež visu cenu summu.
    # dargaka() — atgriež dārgākās preces nosaukumu.

g = IepirkumuGrozs()
g.pievienot("maize", 1.50)
g.pievienot("piens", 1.20)
g.pievienot("siers", 4.80)
# print(g.kopsumma())

# g = IepirkumuGrozs()
# g.pievienot("maize", 1.50)
# g.pievienot("piens", 1.20)
# g.pievienot("siers", 4.80)
# g.kopsumma()     -> 7.5
# g.dargaka()      -> "siers"

class Kvadratvienadojums:
    def __init__(self, x, y, z):
        self.a = x
        self.b = y
        self.c = z
        
    def __str__(self):
        return f"{self.a}x2 + ({self.b}x) + ({self.c})"

    def diskriminants(self):
        return self.b ** 2 - 4 * self.a * self.c

    def saknes(self):
        if self.diskriminants() < 0:
            return []
        elif self.diskriminants() == 0:
            x = -self.b / (2 * self.a)
            return [x]
        else:
            x1 = (-self.b + self.diskriminants() ** 0.5) / (2 * self.a)
            x2 = (-self.b - self.diskriminants() ** 0.5) / (2 * self.a)
            return [x1, x2]

    def x_virsotne(self):
        return -self.b / (2 * self.a)

    def y_virsotne(self):
        x = self.x_virsotne()
        return (self.a * x ** 2) + (self.b * x) + self.c

a = Kvadratvienadojums(1, -4, 3)
# print(a)
# print(len(a.saknes()))
# print(a.saknes())
# print(a.x_virsotne())
# print(a.y_virsotne())

class Temperaturas:
    # Atribūts: merijumi (saraksts ar skaitļiem).
    # pievienot(t) — pievieno jaunu mērījumu.
    # videja() — atgriež vidējo temperatūru.
    # aukstaka() — atgriež mazāko vērtību.
    # siltaka() — atgriež lielāko vērtību.
    # aukstas_dienas() — atgriež, cik mērījumu ir < 0.
    pass


class Balsojums:
    # Atribūts: balsis (vārdnīca {kandidats: balsu_skaits}).
    # balsot(kandidats) — pieskaita vienu balsi.
    # uzvaretajs() — atgriež kandidātu ar lielāko balsu skaitu.
    # rezultati() — atgriež visu vārdnīcu ar balsīm.
    #
    # Piemēri:
    # b = Balsojums()
    # b.balsot("Anna")
    # b.balsot("Juris")
    # b.balsot("Anna")
    # b.uzvaretajs()    -> "Anna"
    # b.rezultati()     -> {"Anna": 2, "Juris": 1}
    pass


# ============================================================
# 10. UZDEVUMI — GRŪTĀKI
# ============================================================

class Laiks:
    def __init__(self, hours, minutes):
        self.h = hours
        self.m = minutes

    def pieskaitit_minutes(self, minutes):
        self.m += minutes
        self.h += (self.m // 60)
        self.m = self.m % 60
        self.h = self.h % 24

    def __str__(self):
        hours = str(self.h)
        minutes = str(self.m)

        if len(hours) < 2:
            hours = "0" + hours

        if len(minutes) < 2:
            minutes = "0" + minutes

        return f"{hours}:{minutes}"

    def __add__(self, other):
        if isinstance(other, Laiks):
            minutes = self.m + other.m
            hours = self.h + other.h + (minutes // 60)
            minutes = minutes % 60
            hours = hours % 24
            return Laiks(hours, minutes)
        else:
            raise Exception("Objects are of different type")

t1 = Laiks(13, 30)
t2 = Laiks(2, 50)
t3 = t1 + t2 # 16:20
t3.pieskaitit_minutes(45)
t3.pieskaitit_minutes(600)
print(t3)

class Vektors:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def length(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if isinstance(other, Vektors): # isinstance pārbauda, vai mainīgais other ir ar tipu Vektors
           resulting_x = self.x + other.x
           resulting_y = self.y + other.y
           return Vektors(resulting_x, resulting_y)
        else:
            raise Exception("Objects are of different type")

v1 = Vektors(5, 3)
v2 = Vektors(2, 4)
v3 = v1 + v2
# print(v1, v2, v3)
# print(v3.length())


class Gramata:
    def __init__(self, virsraksts, autors, lapas):
        self.virsraksts = virsraksts
        self.autors = autors
        self.lapas = lapas

    def apraksts(self):
        return f"{self.virsraksts} - {self.autors} ({self.lapas} lpp.)"


class Biblioteka:
    def __init__(self):
        self.gramatas: list[Gramata] = [] # nofiksējam sarakstu uz specifiski grāmatas tipu

    def pievienot(self, gramata):
        self.gramatas.append(gramata)
        return True

    def meklet_pec_autora(self, autors):
        result = []
        for gramata in self.gramatas:
            if gramata.autors == autors:
                result.append(gramata)
        return result

    def kopejais_lapu_skaits(self):
        sum = 0
        for gramata in self.gramatas:
            sum += gramata.lapas
        return sum

    def biezhakais_autors(self):
        biezhumi = {}

        for gramata in self.gramatas:
            biezhumi[gramata.autors] = biezhumi.get(gramata.autors, 0) + 1

        max_skaits = 0
        max_autors = ""
        for autors, biezhums in biezhumi.items():
            if biezhums > max_skaits:
                max_skaits = biezhums
                max_autors = autors

        return max_autors

g1 = Gramata("Baltā grāmata", "Rainis", 240)
g2 = Gramata("Zelta zirgs", "Rainis", 240)
g3 = Gramata("Raudupiete", "Rūdolfs Blaumanis", 123)

biblio = Biblioteka()
biblio.pievienot(g1)
biblio.pievienot(g2)
biblio.pievienot(g3)
print("biežākais autors:", biblio.biezhakais_autors())
print(biblio.kopejais_lapu_skaits())


class Klase:
    # Atribūti: nosaukums (piem., "10A"), skoleni (saraksts ar Skolens objektiem).
    # pievienot_skolenu(skolens) — pievieno skolēnu sarakstam.
    # videja_atzime() — atgriež visas klases vidējo atzīmi
    #   (visu skolēnu visu atzīmju vidējā).
    # labakais_skolens() — atgriež skolēnu ar augstāko vidējo atzīmi.
    pass


class Parole:
    # Atribūts: teksts (parole kā virkne).
    # garums() — atgriež paroles garumu.
    # ir_stipra() — atgriež True, ja:
    #   - garums ir vismaz 8,
    #   - satur vismaz vienu ciparu,
    #   - satur vismaz vienu lielo burtu.
    # mainit(jauna) — nomaina paroli uz jauno.
    #
    # Piemēri:
    # p = Parole("abc123")
    # p.garums()        -> 6
    # p.ir_stipra()     -> False
    # p.mainit("Parole2026")
    # p.ir_stipra()     -> True
    pass


class Atskanotajs:
    # Atribūts: dziesmas (saraksts ar Dziesma objektiem).
    # pievienot(dziesma) — pievieno dziesmu sarakstam.
    # kopejais_ilgums() — atgriež visu dziesmu ilgumu summu sekundēs.
    # garaka() — atgriež garāko dziesmu (Dziesma objektu).
    # pec_izpilditaja(vards) — atgriež sarakstu ar dotā izpildītāja dziesmām.
    #
    # Piemēri:
    # a = Atskanotajs()
    # a.pievienot(Dziesma("Saule", "Prāta Vētra", 215))
    # a.pievienot(Dziesma("Dzimtene", "Pērkons", 180))
    # a.kopejais_ilgums()          -> 395
    # a.garaka().nosaukums         -> "Saule"
    # a.pec_izpilditaja("Pērkons") -> [Dziesma objekts]
    pass


class Autostavvieta:
    # Atribūti: vietas (kopējais vietu skaits), masinas (saraksts ar numurzīmēm).
    # iebraukt(numurs) — pievieno mašīnu, ja vēl ir brīva vieta.
    #   Atgriež True, ja izdevās, False, ja stāvvieta pilna.
    # izbraukt(numurs) — izņem mašīnu no saraksta, ja tāda ir.
    # brivas_vietas() — atgriež, cik vietu vēl ir brīvas.
    # ir_pilna() — atgriež True, ja nav brīvu vietu.
    #
    # Piemēri:
    # s = Autostavvieta(2)
    # s.iebraukt("AB-1234")   -> True
    # s.iebraukt("CD-5678")   -> True
    # s.iebraukt("EF-9999")   -> False
    # s.brivas_vietas()       -> 0
    # s.izbraukt("AB-1234")
    # s.ir_pilna()            -> False
    pass


class Kalendars:
    # Atribūts: notikumi (vārdnīca {datums: apraksts}).
    #   Datums ir virkne formātā "YYYY-MM-DD".
    # pievienot(datums, apraksts) — pievieno notikumu.
    # dzest(datums) — izdzēš notikumu, ja tāds ir.
    # notikums(datums) — atgriež apraksta tekstu vai None.
    # pec_gada(gads) — atgriež sarakstu ar visu notikumu aprakstiem
    #   no konkrētā gada (gads padots kā skaitlis).
    #
    # Piemēri:
    # k = Kalendars()
    # k.pievienot("2026-01-01", "Jaunais gads")
    # k.pievienot("2026-06-23", "Līgo")
    # k.pievienot("2025-12-24", "Ziemassvētki")
    # k.notikums("2026-01-01")   -> "Jaunais gads"
    # k.pec_gada(2026)           -> ["Jaunais gads", "Līgo"]
    # k.dzest("2026-01-01")
    # k.notikums("2026-01-01")   -> None
    pass


# ============================================================
# 11. FORMATĪVAIS - 29.04.2026
# ============================================================

class Trijsturis:
    # FORMATĪVAIS
    # Atribūti: a, b, c (trijstūra malu garumi).
    # __init__ saņem trīs malu garumus.
    # perimetrs() — atgriež malu summu.
    # ir_vienadmalu() — atgriež True, ja visas trīs malas ir vienādas.
    # ir_taisnlenka() — atgriež True, ja trijstūris ir taisnleņķa
    # laukums() — atgriež laukumu pēc Hērona formulas
    #
    # Piemēri:
    # t = Trijsturis(3, 4, 5)
    # t.perimetrs()        -> 12
    # t.ir_vienadmalu()    -> False
    # t.ir_taisnlenka()    -> True
    # t.laukums()          -> 6.0
    #
    # t2 = Trijsturis(5, 5, 5)
    # t2.ir_vienadmalu()   -> True
    # t2.ir_taisnlenka()   -> False
    pass


class Cilindrs:
    def __init__(self, radiuss, augstums):
        self.radiuss = radiuss
        self.augstums = augstums

    def ir_augstaks_neka(self, cits):
        if self.augstums > cits.augstums:
            return True
        else:
            return False
    # Atribūti: radiuss, augstums.
    # __init__ saņem rādiusu un augstumu.
    # pamata_laukums() — atgriež apļa pamata laukumu (pi * r * r).
    # tilpums() — atgriež cilindra tilpumu (pamata_laukums * augstums).
    # virsmas_laukums() — atgriež pilno virsmas laukumu:
    #   2 * pamata_laukums + 2 * pi * r * augstums.
    # ir_augstaks_neka(cits) — atgriež True, ja šī cilindra
    #   augstums ir lielāks par cits cilindra augstumu.
    #
    # Izmantot pi = 3.14159
    #
    # Piemēri:
    # c = Cilindrs(2, 5)
    # c.pamata_laukums()        -> 12.56636
    # c.tilpums()               -> 62.8318
    # c.virsmas_laukums()       -> 87.96452

c1 = Cilindrs(4, 6)
c2 = Cilindrs(3, 8)

# print(c2.ir_augstaks_neka(c1))