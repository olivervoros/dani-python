# ============================================================
#  PYTHON ALAPOK - GYAKORLÓ ÓRA
#  Változók • input() • Elágazások • Listák • Ciklusok
#  DIÁK VÁLTOZAT
# ============================================================
#
#  Hogyan használd ezt a fájlt?
#  1. Olvasd el az EMLÉKEZTETŐ részt minden téma elején.
#  2. Futtasd a fájlt, és nézd meg, mit írnak ki a példák.
#  3. Oldd meg a feladatokat a "# TODO" sorok helyén.
#     A "pass" sort töröld ki, amikor megírod a megoldást.
#
#  ⭐     = könnyű
#  ⭐⭐   = közepes
#  ⭐⭐⭐ = kihívás
#
#  💡 A fájl megállás nélkül lefut. Ahol a feladat input()-ot kér,
#     ott nyugodtan írd meg az input()-os sort, és futtasd ki.
# ============================================================


# ============================================================
# 1. TÉMA: VÁLTOZÓK
# ============================================================
#
# 📦 EMLÉKEZTETŐ
# A változó olyan, mint egy felcímkézett doboz a kamrában.
#   - A címke a doboz NEVE (pl. "liszt").
#   - A dobozban lévő dolog az ÉRTÉK (pl. 1 kg liszt).
#   - Ha új dolgot teszel a dobozba, a régi kikerül belőle.
#
# A leggyakoribb típusok:
#   str   → szöveg              "Anna"
#   int   → egész szám          28
#   float → tizedes tört        1.68
#   bool  → igaz / hamis        True / False
# ------------------------------------------------------------

nev = "Anna"
kor = 28
magassag = 1.68
diak_e = True

print(nev, kor, magassag, diak_e)
print(type(nev), type(kor), type(magassag), type(diak_e))

# Az érték felülírható (új dolog kerül a dobozba):
kor = kor + 1
print(f"{nev} jövőre {kor} éves lesz.")

# Típusátváltás:
szoveg_szam = "42"
valodi_szam = int(szoveg_szam)
print(valodi_szam + 8)          # 50

# ⚠️ A változónév nem kezdődhet számmal, és nem lehet benne szóköz.
#    Jó: kedvenc_szam     Rossz: 1szam, kedvenc szam
# 💡 Az f-string (f"...{valtozo}...") a legkényelmesebb módja
#    annak, hogy változókat tegyél egy mondatba.


# ---------- FELADATOK ----------

# 1. feladat ⭐
# Hozz létre 4 változót a kedvenc filmedről:
#   - cím (str), megjelenés éve (int),
#   - értékelés 1-10 között (float), láttad-e moziban (bool)
# Írd ki mindet EGY mondatban, f-stringgel.
# Példa: "A Mátrix (1999) filmet 9.5 pontra értékelem. Moziban láttam: True"

# TODO: ide írd a megoldást
pass


# 2. feladat ⭐⭐
# a = 5 és b = 10. Cseréld meg az értékeket, hogy a végén
# a = 10 és b = 5 legyen! Írd ki mindkettőt előtte és utána.
# 💡 Tipp: kellhet egy harmadik "segéd doboz"...

# TODO: ide írd a megoldást
pass


# 3. feladat ⭐⭐
# Egy pizza 3490 Ft. Veszel 3 darabot, és 10% borravalót adsz.
# Számold ki a fizetendő összeget, és írd ki egész forintra kerekítve.
# 💡 Tipp: round()

# TODO: ide írd a megoldást
pass


# ============================================================
# 2. TÉMA: INPUT() - ADATOK BEKÉRÉSE
# ============================================================
#
# 🧾 EMLÉKEZTETŐ
# Az input() olyan, mint a pincér, aki megkérdezi, mit kérsz,
# és felírja egy cetlire.
#   - A cetlire MINDIG SZÖVEG kerül, akkor is, ha számot mondasz!
#   - Ha számolni akarsz vele, át kell váltani: int() vagy float().
# ------------------------------------------------------------

# Élő változat (vedd ki a kommentből, ha ki akarod próbálni):
# nev = input("Hogy hívnak? ")
# kor_szoveg = input("Hány éves vagy? ")
nev = "Bence"           # fix érték, hogy a fájl megállás nélkül fusson
kor_szoveg = "17"

kor = int(kor_szoveg)
print(f"Szia {nev}! 10 év múlva {kor + 10} éves leszel.")

# A különbség szöveg és szám között:
print("5" + "3")            # 53  → két szöveg összeragasztva
print(int("5") + int("3"))  # 8   → két szám összeadva

# ⚠️ "5" + 3 hibát ad (TypeError): szöveget és számot nem lehet
#    összeadni. Előbb váltsd át!
# 💡 Rövidebben egy sorban: kor = int(input("Hány éves vagy? "))


# ---------- FELADATOK ----------

# 4. feladat ⭐
# Kérd be a felhasználó nevét és kedvenc ételét, majd írd ki:
# "Szia Péter, a kedvenc ételed a lecsó!"

# TODO: ide írd a megoldást
pass


# 5. feladat ⭐⭐
# Kérj be két számot, és írd ki az összegüket, különbségüket,
# szorzatukat és hányadosukat (4 külön sorban).

# TODO: ide írd a megoldást
pass


# 6. feladat ⭐⭐
# Hőmérséklet-átváltó: kérj be egy Celsius értéket (lehet tizedes is!),
# és váltsd át Fahrenheitre:   F = C * 9 / 5 + 32
# Az eredményt 1 tizedesjegyre írd ki.
# 💡 Tipp: f"{eredmeny:.1f}"

# TODO: ide írd a megoldást
pass


# ============================================================
# 3. TÉMA: ELÁGAZÁSOK (if / elif / else)
# ============================================================
#
# 🚦 EMLÉKEZTETŐ
# Reggel az ablakon kinézve döntesz:
#   HA esik az eső       → viszek esernyőt        (if)
#   KÜLÖNBEN HA süt a nap → viszek napszemüveget   (elif)
#   KÜLÖNBEN             → nem viszek semmit      (else)
# A Python fentről lefelé nézi a feltételeket, és csak az
# ELSŐ igaz ágat futtatja le.
#
# Összehasonlítások:
#   ==  egyenlő          !=  nem egyenlő
#   >   nagyobb          <   kisebb
#   >=  nagyobb/egyenlő  <=  kisebb/egyenlő
# Összekötők:
#   and → mindkettő igaz legyen
#   or  → legalább az egyik igaz legyen
#   not → megfordítja (igazból hamis lesz)
# ------------------------------------------------------------

homerseklet = 18

if homerseklet >= 25:
    print("Rövidnadrág idő!")
elif homerseklet >= 15:
    print("Elég egy pulóver.")
else:
    print("Vedd fel a kabátot!")

kor = 20
van_jegye = True

if kor >= 18 and van_jegye:
    print("Bemehetsz a koncertre.")
else:
    print("Sajnos nem mehetsz be.")

# ⚠️ =  jelentése: "tedd bele a dobozba" (értékadás)
#    == jelentése: "egyenlő-e?" (összehasonlítás)
# ⚠️ Ne felejtsd el a kettőspontot (:) és a behúzást (4 szóköz)!
# 💡 A % (maradékos osztás) jól jön: szam % 2 == 0 → páros szám


# ---------- FELADATOK ----------

# 7. feladat ⭐
# Kérj be egy egész számot, és írd ki, hogy páros vagy páratlan.

# TODO: ide írd a megoldást
pass


# 8. feladat ⭐⭐
# Jegykalkulátor: kérj be egy pontszámot (0-100), és írd ki a jegyet:
#   90-100 → 5,   75-89 → 4,   60-74 → 3,   45-59 → 2,   0-44 → 1
# Ha a pontszám 0-nál kisebb vagy 100-nál nagyobb,
# írd ki: "Érvénytelen pontszám!"

# TODO: ide írd a megoldást
pass


# 9. feladat ⭐⭐⭐
# Mozijegy-pénztár: kérd be a néző korát és a hét napját.
#   - Alapár: 2500 Ft
#   - 14 év alatt: 1500 Ft
#   - 65 év felett: 1800 Ft
#   - Szerdán MINDENKI további 500 Ft kedvezményt kap.
# Írd ki a végső jegyárat.
# 💡 Tipp: előbb döntsd el az árat a kor alapján, aztán egy KÜLÖN
#    if-fel vond le a szerdai kedvezményt.

# TODO: ide írd a megoldást
pass


# ============================================================
# 4. TÉMA: LISTÁK
# ============================================================
#
# 🛒 EMLÉKEZTETŐ
# A lista olyan, mint egy bevásárlólista egy papíron:
#   - Több tétel van rajta, sorrendben.
#   - Hozzáírhatsz (append), kihúzhatsz (remove),
#     megszámolhatod a tételeket (len).
#   - A Python 0-tól számoz, mint a lift: a földszint a 0. emelet!
#
#   bevasarlas = ["kenyér", "tej", "alma"]
#   index:           0        1      2
#   hátulról:       -3       -2     -1
# ------------------------------------------------------------

bevasarlas = ["kenyér", "tej", "alma"]

print(bevasarlas[0])        # kenyér (első)
print(bevasarlas[-1])       # alma (utolsó)

bevasarlas.append("sajt")   # hozzáadás a végére
bevasarlas.remove("tej")    # törlés érték alapján
bevasarlas[0] = "kifli"     # csere index alapján
print(bevasarlas)           # ['kifli', 'alma', 'sajt']
print(len(bevasarlas))      # 3
print("alma" in bevasarlas) # True  → benne van-e?

szamok = [4, 8, 15, 16, 23, 42]
print(sum(szamok), min(szamok), max(szamok))   # 108 4 42

szamok.sort(reverse=True)   # rendezés csökkenő sorrendbe
print(szamok)

# ⚠️ Ha nem létező indexet kérsz (pl. bevasarlas[10]),
#    IndexError hibát kapsz.
# 💡 Szeletelés: szamok[1:3] → az 1. és 2. indexű elem (a 3. már nem!)


# ---------- FELADATOK ----------

# 10. feladat ⭐
# Hozz létre egy listát 5 kedvenc városodról.
# Írd ki az elsőt, az utolsót, és hogy hány város van a listában.

# TODO: ide írd a megoldást
pass


# 11. feladat ⭐⭐
# Adott a jegyeid listája:
jegyek = [5, 3, 4, 5, 2, 4]
# a) Adj hozzá egy új 5-öst a listához.
# b) Számold ki az átlagot, és írd ki 2 tizedesre.
# c) Írd ki a legjobb és a legrosszabb jegyet.

# TODO: ide írd a megoldást
pass


# 12. feladat ⭐⭐
gyumolcsok = ["alma", "banán", "körte"]
# Kérj be egy gyümölcsnevet.
#   - Ha benne van a listában: "Van raktáron!"
#   - Ha nincs: add hozzá a listához, és írd ki a frissített listát.

# TODO: ide írd a megoldást
pass


# ============================================================
# 5. TÉMA: CIKLUSOK (for / while)
# ============================================================
#
# 🔁 EMLÉKEZTETŐ
# FOR ciklus = a postás, aki végigmegy az utca összes házán.
#   Előre tudja, hány ház van, és mindegyikhez bekopog.
#
# WHILE ciklus = levesfőzés: addig kavargatod, AMÍG fel nem forr.
#   Előre nem tudod, hányszor kell kavarni, csak a feltételt.
#
# range(1, 6) → 1, 2, 3, 4, 5   (a 6 már NINCS benne!)
# break    → azonnal kilép a ciklusból
# continue → átugorja a kör hátralévő részét, jön a következő kör
# ------------------------------------------------------------

# for: végigmegy a lista elemein
for gyumolcs in ["alma", "körte", "szilva"]:
    print(f"A kosárban van: {gyumolcs}")

# for + range: számok sorozata
for i in range(1, 6):
    print(i, end=" ")
print()

# Összegyűjtés ciklussal ("gyűjtő doboz")
osszeg = 0
for szam in [10, 20, 30]:
    osszeg += szam          # ugyanaz, mint: osszeg = osszeg + szam
print(f"Összeg: {osszeg}")

# while: amíg a feltétel igaz
visszaszamlalo = 5
while visszaszamlalo > 0:
    print(visszaszamlalo)
    visszaszamlalo -= 1
print("Kilövés! 🚀")

# break: kilépés, ha megvan, amit keresünk
for szam in range(1, 100):
    if szam * szam > 50:
        print(f"Az első szám, aminek a négyzete 50-nél nagyobb: {szam}")
        break

# ⚠️ while ciklusnál ne felejtsd el módosítani a változót,
#    különben VÉGTELEN CIKLUS lesz! (Leállítás: Ctrl + C)
# ⚠️ Ne törölj elemet abból a listából, amin éppen végigmész a for
#    ciklussal, mert elemek maradhatnak ki. Gyűjts inkább új listába!


# ---------- FELADATOK ----------

# 13. feladat ⭐
# Írd ki for ciklussal a 7-es szorzótáblát:
# 7 x 1 = 7
# 7 x 2 = 14
# ...
# 7 x 10 = 70

# TODO: ide írd a megoldást
pass


# 14. feladat ⭐⭐
# Egy hét hőmérsékletei:
homersekletek = [12, 18, 25, 30, 8, 22, 27]
# a) Számold meg, hány napon volt 20 foknál melegebb.
# b) Ezeket a hőmérsékleteket gyűjtsd egy új listába (meleg_napok),
#    és írd ki.

# TODO: ide írd a megoldást
pass


# 15. feladat ⭐⭐⭐
# Számkitaláló játék!
#   - titkos_szam = 7
#   - Kérj be tippeket while ciklusban, amíg el nem találja.
#   - Minden rossz tipp után írd ki: "Nagyobb!" vagy "Kisebb!"
#   - A végén írd ki, hány tippből sikerült.
# 💡 Tipp: kell egy számláló változó (probalkozas = 0).

# TODO: ide írd a megoldást
pass


# ============================================================
# 🏆 ZÁRÓ FELADAT ⭐⭐⭐ (minden téma együtt)
# ============================================================
#
# 16. feladat: MINI KASSZA
# Készíts egy egyszerű pénztárgépet!
#
#   1. while ciklusban kérd be a termék nevét.
#      Ha a felhasználó azt írja, hogy "kész", lépj ki a ciklusból.
#   2. Ha nem "kész", kérd be a termék árát is (egész szám, Ft).
#   3. A nevet tárold a "termekek", az árat az "arak" listában.
#   4. A ciklus után:
#      a) for ciklussal írd ki a blokkot tételesen:
#         kenyér ........ 650 Ft
#      b) Írd ki a végösszeget.
#      c) Ha a végösszeg 10 000 Ft felett van, adj 10% kedvezményt,
#         és írd ki a kedvezményes árat is.
#      d) Írd ki a legdrágább terméket és az árát.
#
# 💡 Tipp: a "while True:" + "break" párossal könnyű olyan ciklust
#    írni, ami addig fut, amíg a felhasználó ki nem lép.

# TODO: ide írd a megoldást
pass


# ============================================================
# ✅ AMIT MA GYAKOROLTUNK
# ============================================================
#
#  VÁLTOZÓK    nev = "Anna", típusok: str, int, float, bool
#              átváltás: int(), float(), str()  •  f"{valtozo}"
#
#  INPUT       valasz = input("Kérdés: ")  → MINDIG szöveg!
#              szam = int(input("Szám: "))
#
#  ELÁGAZÁS    if / elif / else  •  == != > < >= <=
#              and / or / not  •  szam % 2 == 0 → páros
#
#  LISTÁK      lista[0], lista[-1], append(), remove(), len()
#              sum(), min(), max(), sort(), "x" in lista
#
#  CIKLUSOK    for elem in lista:  •  for i in range(1, 11):
#              while feltetel:  •  break  •  continue
#              gyűjtő változó: osszeg += szam
#
#  Szép munka! 🎉
# ============================================================