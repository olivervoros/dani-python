"""
Az Édeském cukrázdában áruljak Budapest egyik legfinomabb mindenmentes islerjét.
Az elmúlt négy hét napi eladásait tároljuk el egy listában. A napi eladásokat
most reprezentálja egy 0 és 100 közötti véletlenszám!
"""

"""
1. feladat:
Hozzunk létre a megfelelő méretű listát és töltsük fel a szükséges adatokkal,
majd pedig a példában látható módon írjuk ki az adatokat a kimenetre!
PÉLDA:
1. nap: 34 db
2. nap: 56 db
...
28. nap: 81 db
"""

import random
eladasok = []
for _ in range(28):
    eladasok.append(random.randint(0, 100))

i = 0
while i < len(eladasok):
    print(f"{i + 1}. nap: {eladasok[i]} db")
    i += 1

"""
2. feladat (HF):
Melyik volt az a nap, amikor a legkevesebb islert adta el a cukrázda úgy, hogy
az adott napon legalább 70 isler eladásra került?
PÉLDA:
A feltételeknek megfelelő nap sorszáma: 19.
Eladott sütik száma: 72 db
vagy
Nem volt a feltételnek megfelelő nap.
"""
"""
i = 0
while i < len(eladasok):
    if eladasok[i] < 70:
        print("Nem volt a feltételnek megfelelő nap.")
"""
min_eladas = 101
min_nap = 0

i = 0
while i < len(eladasok):
    if eladasok[i] >= 70:
        if eladasok[i] < min_eladas:
            min_eladas = eladasok[i]
            min_nap = i + 1
    i += 1

if min_nap != 0:
        print(f"A feltételeknek megfelelő nap sorszáma: {min_nap}.")
        print(f"Eladott sütik száma: {min_eladas} db")
else:
    print("Nem volt a feltételnek megfelelő nap.")


# ============================================================
#  PYTHON ALAPOK 2 - GYAKORLÓ ÓRA
#  print • input() • Elágazások • Ciklusok • Függvények
#  Beágyazott while • Listák és lista-műveletek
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
#  💡 A feladatok számozása az előző órától folytatódik (17-től).
#  💡 A fájl megállás nélkül lefut. Ahol a feladat input()-ot kér,
#     ott nyugodtan írd meg az input()-os sort, és futtasd ki.
# ============================================================


# ============================================================
# 1. TÉMA: PRINT() - KIÍRÁS SZÉPEN
# ============================================================
#
# 📢 EMLÉKEZTETŐ
# A print() olyan, mint a hangosbemondó a pályaudvaron:
# bármit odaadsz neki, kimondja. De meg is lehet kérni, HOGYAN
# mondja:
#   sep=" "   → mit tegyen az elemek KÖZÉ (alapból szóköz)
#   end="\n"  → mit tegyen a VÉGÉRE (alapból új sor)
#
# Az f-stringben formázni is lehet, mint egy táblázatban:
#   {ar:.2f}    → 2 tizedesjegy
#   {nev:<10}   → balra igazítva, 10 karakter szélesen
#   {szam:>6}   → jobbra igazítva, 6 karakter szélesen
#   {nev:^10}   → középre igazítva
# Különleges jelek a szövegben:
#   \n → új sor      \t → tabulátor (nagyobb köz)
# ------------------------------------------------------------

print("Szia", "Világ")                  # Szia Világ
print("2026", "12", "10", sep=".")      # 2026.12.10
print("Betöltés", end="... ")
print("kész!")                          # Betöltés... kész!

print("=" * 30)                         # 30 darab egyenlőségjel

ar = 1234.5
print(f"Ár: {ar:.2f} Ft")               # Ár: 1234.50 Ft

print(f"{'Termék':<10}|{'Ár':>8}")
print(f"{'kenyér':<10}|{650:>8}")
print(f"{'sajt':<10}|{2890:>8}")

print("Első sor\nMásodik sor")
print("Név:\tAnna")

# ⚠️ Az f-stringben a szöveget más idézőjelbe tedd, mint a külsőt:
#    f"{'Termék':<10}"  ← kívül dupla, belül szimpla idézőjel.
# 💡 A print() üresen hívva egy üres sort ír ki: print()


# ---------- FELADATOK ----------

# 17. feladat ⭐
# Készíts névjegykártyát! Az eredmény így nézzen ki:
# ******************************
# Név:      Kiss Anna
# Munka:    grafikus
# Város:    Miskolc
# ******************************
# 💡 Tipp: "*" * 30

# TODO: ide írd a megoldást
pass


# 18. feladat ⭐⭐
# a) Írd ki EGY print()-tel, a sep segítségével:  alma, körte, szilva
# b) Írd ki EGY print()-tel, a sep segítségével:  2026-12-10
#    (a három szám legyen külön: 2026, 12, 10)
# c) Írd ki for ciklussal és end-del, egy sorban:  1 | 2 | 3 | 4 | 5 |

# TODO: ide írd a megoldást
pass


# 19. feladat ⭐⭐
# Adott két lista:
termekek = ["kenyér", "tej", "vaj", "sajt"]
arak = [650, 420, 890, 2890]
# Írd ki szép táblázatban, f-string igazítással:
# Termék     |       Ár
# ---------------------
# kenyér     |   650 Ft
# tej        |   420 Ft
# vaj        |   890 Ft
# sajt       |  2890 Ft
# 💡 Tipp: for i in range(len(termekek)):

# TODO: ide írd a megoldást
pass


# ============================================================
# 2. TÉMA: INPUT() - BEKÉRÉS ÉS ELLENŐRZÉS
# ============================================================
#
# 🛎️ EMLÉKEZTETŐ
# Az input() a hotel recepciósa: megkérdez, és felírja a választ
# egy cetlire. A cetlin MINDIG SZÖVEG van!
# Egy jó recepciós a cetlit rendbe is teszi:
#   .strip()    → levágja a felesleges szóközöket az elejéről/végéről
#   .lower()    → kisbetűssé alakít ("IGEN" → "igen")
#   .upper()    → nagybetűssé alakít
#   .isdigit()  → True, ha a szöveg CSAK számjegyekből áll
# ------------------------------------------------------------

# Élő változat (vedd ki a kommentből, ha ki akarod próbálni):
# valasz = input("Kérsz kávét? (igen/nem) ")
valasz = "  IGEN "       # fix érték, hogy a fájl megállás nélkül fusson

valasz = valasz.strip().lower()
if valasz == "igen":
    print("Készül a kávé! ☕")
else:
    print("Rendben, akkor nem.")

# szoveg = input("Hány éves vagy? ")
szoveg = "25"
if szoveg.isdigit():
    kor = int(szoveg)
    print(f"Jövőre {kor + 1} éves leszel.")
else:
    print("Ez nem szám!")

szo = "Python"
print(len(szo), szo[0], szo[-1])        # 6 P n

# ⚠️ Ha a felhasználó "abc"-t ír, az int("abc") hibát ad (ValueError).
#    Ezért érdemes előbb .isdigit()-tel megnézni.
# ⚠️ Az .isdigit() a negatív számokra ("-5") és a tizedesekre ("3.5")
#    False-t ad, mert a "-" és a "." nem számjegy.


# ---------- FELADATOK ----------

# 20. feladat ⭐
# Kérd be a felhasználó nevét és születési évét.
# Írd ki: "Szia Anna! 2026-ban 30 éves leszel."

# TODO: ide írd a megoldást
pass


# 21. feladat ⭐⭐
# Kérj be egy szót (a felhasználó véletlenül szóközöket is írhat
# elé és mögé!). Tisztítsd meg, majd írd ki:
#   - csupa nagybetűvel
#   - hány betűből áll
#   - az első és az utolsó betűjét
# 💡 Tipp: szo = input("Írj egy szót: ").strip()
# 💡 Bónusz: írd ki visszafelé is!  szo[::-1]

# TODO: ide írd a megoldást
pass


# 22. feladat ⭐⭐
# Kérd be a felhasználó életkorát.
#   - Ha a beírt szöveg NEM csak számjegy: "Ez nem szám!"
#   - Ha szám, és 18 alatti: "Kiskorú vagy."
#   - Ha szám, és legalább 18: "Nagykorú vagy."
# 💡 Tipp: először .isdigit(), és csak UTÁNA int()!

# TODO: ide írd a megoldást
pass


# ============================================================
# 3. TÉMA: ELÁGAZÁSOK (if / elif / else)
# ============================================================
#
# 🧭 EMLÉKEZTETŐ
# Az elágazás olyan, mint a GPS egy útkereszteződésnél:
# megnézi a helyzetet, és csak EGY irányba küld tovább.
#
# Elágazás az elágazásban (beágyazott if):
#   Először: "Van jegyed?"  → csak ha igen, akkor jön a kérdés:
#            "Elmúltál 18?"
#
# 💡 Az összefűzött összehasonlítás olvashatóbb:
#    if 10 <= x <= 20:   ugyanaz, mint   if x >= 10 and x <= 20:
# ------------------------------------------------------------

van_jegye = True
kor = 16

if van_jegye:
    if kor >= 18:
        print("Bemehetsz a koncertre.")
    else:
        print("Van jegyed, de csak felnőtt kísérővel jöhetsz.")
else:
    print("Előbb vegyél jegyet!")

pontszam = 15
if 10 <= pontszam <= 20:
    print("A pontszám 10 és 20 között van.")

# ⚠️ Az and és or keverésekor használj zárójelet, hogy egyértelmű
#    legyen, mi tartozik össze: if a > 0 and (b > 0 or c > 0):


# ---------- FELADATOK ----------

# 23. feladat ⭐
# Kérj be egy egész számot, és írd ki, hogy pozitív, negatív vagy nulla.
# 💡 Tipp: itt int(input(...)) kell, mert negatív is lehet.

# TODO: ide írd a megoldást
pass


# 24. feladat ⭐⭐
# Szökőév-vizsgáló: kérj be egy évszámot, és írd ki, hogy szökőév-e.
# A szabály:
#   - szökőév, ha osztható 4-gyel,
#   - KIVÉVE, ha osztható 100-zal,
#   - DE mégis szökőév, ha osztható 400-zal.
# Teszteld: 2024 → igen, 1900 → nem, 2000 → igen, 2026 → nem

# TODO: ide írd a megoldást
pass


# 25. feladat ⭐⭐⭐
# Háromszög-vizsgáló: kérj be három oldalhosszt (a, b, c).
# 1) Ha bármelyik két oldal összege NEM nagyobb a harmadiknál:
#    "Ebből nem lehet háromszöget szerkeszteni."
# 2) Különben írd ki, milyen a háromszög:
#    - mindhárom oldal egyenlő  → "egyenlő oldalú"
#    - két oldal egyenlő        → "egyenlő szárú"
#    - különben                 → "általános"
# Teszteld: (3, 3, 3), (5, 5, 8), (3, 4, 5), (1, 2, 10)

# TODO: ide írd a megoldást
pass


# ============================================================
# 4. TÉMA: CIKLUSOK (for / while)
# ============================================================
#
# 🏃 EMLÉKEZTETŐ
# FOR = futás a pályán, ahol előre tudod, hány kört mész.
# WHILE = futás, AMÍG el nem fáradsz: nem tudod előre, hány kör lesz.
#
# Új trükkök:
#   range(0, 21, 5)   → 0, 5, 10, 15, 20     (lépésköz: 5)
#   range(5, 0, -1)   → 5, 4, 3, 2, 1        (visszafelé)
#   for betu in "alma":  → szövegen is végig lehet menni!
#   for i, elem in enumerate(lista):  → sorszám + elem egyszerre
# ------------------------------------------------------------

for i in range(0, 21, 5):
    print(i, end=" ")
print()

for i in range(5, 0, -1):
    print(i, end=" ")
print("Start!")

for betu in "alma":
    print(betu.upper(), end="-")
print()

nevek = ["Anna", "Béla", "Csilla"]
for sorszam, nev in enumerate(nevek, start=1):
    print(f"{sorszam}. {nev}")

# while: addig duplázunk, amíg el nem érjük az 1000-et
szam = 1
lepes = 0
while szam < 1000:
    szam = szam * 2
    lepes += 1
print(f"{lepes} duplázás után: {szam}")    # 10 duplázás után: 1024

# ⚠️ range(5, 0, -1) a 0-t már NEM írja ki (a vége mindig kimarad).
# 💡 Ha tudod, hányszor kell: for. Ha csak a feltételt tudod: while.


# ---------- FELADATOK ----------

# 26. feladat ⭐
# Írd ki egy sorban (end=" ") az összes 3-mal osztható számot
# 1 és 50 között.
# 💡 Két megoldás is van: if + % VAGY range lépésközzel!

# TODO: ide írd a megoldást
pass


# 27. feladat ⭐⭐
# Számold meg, hány magánhangzó van ebben a mondatban:
mondat = "Az informatika tanár ma Pythont tanít"
# 💡 Tipp: maganhangzok = "aáeéiíoóöőuúüű"
#    Menj végig a mondat betűin, és nézd meg: betu.lower() in maganhangzok

# TODO: ide írd a megoldást
pass


# 28. feladat ⭐⭐
# Megtakarítás: a bankszámládon 100 000 Ft van, évi 5% kamattal.
# Hány év múlva lesz legalább 200 000 Ft? Írd ki az évek számát
# és a végső összeget is (egész forintra kerekítve).
# 💡 Tipp: while osszeg < 200000:  ... osszeg = osszeg * 1.05

# TODO: ide írd a megoldást
pass


# ============================================================
# 5. TÉMA: FÜGGVÉNYEK (def)
# ============================================================
#
# ☕ EMLÉKEZTETŐ
# A függvény olyan, mint egy kávégép:
#   - Egyszer megépíted (def), utána bármikor használhatod (hívás).
#   - Beteszed az alapanyagot   → PARAMÉTER  (pl. kávébab, víz)
#   - Kiadja a kész kávét        → RETURN     (visszatérési érték)
#   - Ha nem mondod, milyen erős legyen, a gyári beállítást
#     használja                  → ALAPÉRTELMEZETT paraméter
#
# print vs return:
#   print  → a gép KIABÁLJA, hogy kész a kávé (de nem kapod meg)
#   return → a gép A KEZEDBE ADJA a kávét (tovább tudod használni)
# ------------------------------------------------------------

def udvozles(nev):
    print(f"Szia, {nev}!")

udvozles("Anna")
udvozles("Béla")


def negyzet(x):
    return x * x

eredmeny = negyzet(7)
print(eredmeny + 1)                     # 50


def ar_afaval(netto, afa=27):
    return round(netto * (1 + afa / 100))

print(ar_afaval(1000))                  # 1270 (alapértelmezett 27%)
print(ar_afaval(1000, 5))               # 1050


# Egy függvény több értéket is visszaadhat:
def min_max(lista):
    return min(lista), max(lista)

legkisebb, legnagyobb = min_max([4, 9, 1, 7])
print(legkisebb, legnagyobb)            # 1 9

# ⚠️ A def csak MEGÉPÍTI a gépet, nem indítja el! Hívni is kell:
#    udvozles("Anna")
# ⚠️ A return után a függvény AZONNAL véget ér, az alatta lévő
#    sorok nem futnak le.
# ⚠️ Ha a függvényben nincs return, az eredménye None.
# 💡 A függvényt mindig a hívás ELŐTT kell definiálni a fájlban.


# ---------- FELADATOK ----------

# 29. feladat ⭐
# Írj egy bemutatkozas(nev, varos) függvényt, ami kiírja:
# "Szia! A nevem Anna, és Miskolcon élek."  (a városnév ragozás nélkül
# is jó, pl. "és a városom: Miskolc")
# Hívd meg 3 különböző névvel és várossal.

# TODO: ide írd a megoldást
pass


# 30. feladat ⭐⭐
# Írj egy paros_e(szam) függvényt, ami True-t ad vissza (return!),
# ha a szám páros, különben False-t.
# Teszteld egy for ciklussal ezekre: [4, 7, 10, 13, 0]
# Kimenet például:  4 páros? True

# TODO: ide írd a megoldást
pass


# 31. feladat ⭐⭐
# Írj egy celsius_fahrenheit(c) függvényt (F = C * 9 / 5 + 32),
# ami visszaadja az átváltott értéket.
# Készíts vele táblázatot -10 és 40 fok között, 10 fokonként:
#   -10 °C =   14.0 °F
#     0 °C =   32.0 °F
#   ...
# 💡 Tipp: range(-10, 41, 10) és f"{c:>4} °C = {f:>6.1f} °F"

# TODO: ide írd a megoldást
pass


# 32. feladat ⭐⭐
# Írj egy erdemjegy(pontszam) függvényt, ami VISSZAADJA a jegyet:
#   90-100 → 5,   75-89 → 4,   60-74 → 3,   45-59 → 2,   0-44 → 1
# Majd használd ezen a listán, és írd ki mindenki jegyét:
pontok = [95, 78, 61, 50, 30]
# Kimenet például:  95 pont → 5-ös

# TODO: ide írd a megoldást
pass


# 33. feladat ⭐⭐⭐
# Írj egy statisztika(lista) függvényt, ami visszaadja a lista
# legkisebb elemét, legnagyobb elemét és átlagát (3 értéket!).
# A nehezítés: NE használd a min(), max() és sum() függvényeket,
# hanem számold ki őket saját ciklussal!
# Teszteld: [12, 5, 8, 21, 3, 15]  →  3, 21, 10.67
# 💡 Tipp: a legkisebb kezdőértéke legyen a lista első eleme.

# TODO: ide írd a megoldást
pass


# ============================================================
# 6. TÉMA: BEÁGYAZOTT WHILE CIKLUS
# ============================================================
#
# 🕐 EMLÉKEZTETŐ
# Gondolj egy órára:
#   - A percmutató körbe megy 60-at   → BELSŐ ciklus
#   - Minden teljes kör után az óramutató egyet lép → KÜLSŐ ciklus
# A belső ciklus a külső MINDEN egyes körében végigfut elölről.
#
# Másik példa: a takarító minden emeleten (külső) végigmegy
# az összes szobán (belső).
#
# while sor <= 3:              ← külső: emeletek
#     oszlop = 1               ← ⚠️ a belső számlálót itt nullázd!
#     while oszlop <= 4:       ← belső: szobák
#         ...
#         oszlop += 1
#     sor += 1
# ------------------------------------------------------------

sor = 1
while sor <= 3:
    oszlop = 1
    while oszlop <= 4:
        print("*", end=" ")
        oszlop += 1
    print()                 # sor vége → új sor
    sor += 1

# Koordináták kiírása: melyik emelet, melyik szoba?
emelet = 1
while emelet <= 2:
    szoba = 1
    while szoba <= 3:
        print(f"{emelet}. emelet / {szoba}. szoba", end="   ")
        szoba += 1
    print()
    emelet += 1

# ⚠️ A LEGGYAKORIBB HIBA: a belső számláló (oszlop = 1) a külső
#    ciklus ELÉ kerül. Ilyenkor a belső ciklus csak az első körben
#    fut le, utána már nem, mert az oszlop "elfogyott".
# ⚠️ A break csak a SAJÁT (legbelső) ciklusából lép ki,
#    a külső ciklus megy tovább.
# 💡 A print() a belső ciklus UTÁN, de a külső ciklusban van:
#    ez zárja le a sort.


# ---------- FELADATOK ----------

# 34. feladat ⭐
# Rajzolj beágyazott while ciklussal egy 4 sor magas és 6 oszlop
# széles téglalapot "#" jelekből:
# # # # # # #
# # # # # # #
# # # # # # #
# # # # # # #

# TODO: ide írd a megoldást
pass


# 35. feladat ⭐⭐
# a) Rajzolj háromszöget beágyazott while ciklussal:
# *
# * *
# * * *
# * * * *
# * * * * *
# b) És fordítva is:
# * * * * *
# * * * *
# ...
# *
# 💡 Tipp: a belső ciklus addig menjen, amíg oszlop <= sor.

# TODO: ide írd a megoldást
pass


# 36. feladat ⭐⭐
# Írd ki a szorzótáblát 1-től 5-ig, beágyazott while ciklussal,
# szép oszlopokba igazítva:
#    1   2   3   4   5
#    2   4   6   8  10
#    3   6   9  12  15
#    4   8  12  16  20
#    5  10  15  20  25
# 💡 Tipp: print(f"{sor * oszlop:4}", end="")

# TODO: ide írd a megoldást
pass


# 37. feladat ⭐⭐⭐
# Többkörös számkitaláló!
#   - KÜLSŐ while: egy-egy játékkör. A kör végén kérdezd meg:
#     "Játszol még? (igen/nem)". Ha "nem", vége a programnak.
#   - BELSŐ while: tippelés, amíg el nem találja a titkos számot.
#     Minden rossz tipp után: "Nagyobb!" vagy "Kisebb!"
#   - Minden kör végén írd ki, hány tippből sikerült.
#   - A program legvégén írd ki, hány kört játszott összesen.
# 💡 Titkos szám: import random → random.randint(1, 20)
# 💡 Tipp: a tippszámlálót a KÜLSŐ ciklus elején nullázd!

# TODO: ide írd a megoldást
pass


# ============================================================
# 7. TÉMA: LISTÁK ÉS LISTA-MŰVELETEK
# ============================================================
#
# 🚂 EMLÉKEZTETŐ
# A lista olyan, mint egy vonat, a kocsik az elemek:
#   append(x)      → új kocsi a vonat VÉGÉRE
#   insert(i, x)   → új kocsi BEÉKELÉSE az i. helyre
#   pop()          → az UTOLSÓ kocsi lekapcsolása (és megkapod!)
#   pop(i)         → az i. kocsi lekapcsolása
#   remove(x)      → az első x tartalmú kocsi lekapcsolása
#   extend(lista2) → egy másik vonat hozzácsatolása
#   index(x)       → hányadik kocsiban van x?
#   count(x)       → hány kocsiban van x?
#   reverse()      → megfordítja a vonatot
#   sort()         → helyben rendez  /  sorted(lista) → új, rendezett lista
#   lista[1:4]     → szeletelés: 1., 2., 3. kocsi
# ------------------------------------------------------------

vonat = ["mozdony", "kocsi1", "kocsi2"]
vonat.append("kocsi3")
vonat.insert(1, "étkezőkocsi")
print(vonat)    # ['mozdony', 'étkezőkocsi', 'kocsi1', 'kocsi2', 'kocsi3']

utolso = vonat.pop()
print(f"Lekapcsoltuk: {utolso}, maradt: {vonat}")

vonat.extend(["kocsi4", "kocsi5"])
print(vonat.index("kocsi1"))            # 2

szamok = [5, 3, 8, 3, 1]
print(szamok.count(3))                  # 2
rendezett = sorted(szamok)              # új lista, az eredeti marad
print(szamok, rendezett)                # [5, 3, 8, 3, 1] [1, 3, 3, 5, 8]
szamok.reverse()
print(szamok)                           # [1, 3, 8, 3, 5]
print(szamok[1:4])                      # [3, 8, 3]

# Másolás csapda!
a = [1, 2, 3]
b = a           # NEM másolat! Ugyanarra a vonatra mutat két tábla.
c = a.copy()    # ez valódi másolat
a.append(4)
print(b)        # [1, 2, 3, 4]  ← b is megváltozott!
print(c)        # [1, 2, 3]     ← c nem

# ⚠️ A sort() és a reverse() helyben dolgozik, és None-t ad vissza:
#    lista = lista.sort()  → a lista None lesz!
# ⚠️ A remove(x) és az index(x) hibát ad, ha x nincs a listában.
#    Előbb nézd meg: if x in lista:
# ⚠️ Ne törölj abból a listából, amin éppen for ciklussal mész végig!
#    Gyűjts inkább egy új listába.


# ---------- FELADATOK ----------

# 38. feladat ⭐
# Sorban állás a pékségben:
sor = ["Anna", "Béla", "Csaba"]
# a) Dóra beáll a sor végére.
# b) Elek (törzsvendég) a sor ELEJÉRE áll.
# c) Az első embert kiszolgálják: vedd ki a sorból, és írd ki:
#    "Kiszolgálva: Elek"
# d) Béla megunta és elment: töröld a sorból.
# Minden lépés után írd ki a sort!

# TODO: ide írd a megoldást
pass


# 39. feladat ⭐⭐
szamok = [3, 7, 3, 9, 1, 3, 8]
# a) Hányszor szerepel benne a 3-as?
# b) Hányadik helyen (index) van a 9-es?
# c) Írd ki rendezve úgy, hogy az EREDETI lista ne változzon!
#    (Írd ki utána az eredetit is, hogy lásd.)
# d) Írd ki az első három és az utolsó három elemét szeleteléssel.
# e) Fordítsd meg a listát, és írd ki.

# TODO: ide írd a megoldást
pass


# 40. feladat ⭐⭐
adatok = [4, -2, 7, 4, 0, -5, 7, 9, 4, -1]
# a) Készíts egy új listát (egyedi), amiben minden szám csak egyszer
#    szerepel, az eredeti sorrendben:  [4, -2, 7, 0, -5, 9, -1]
# b) Készíts egy új listát (pozitivak), amiben csak a 0-nál nagyobb
#    számok vannak:  [4, 7, 4, 7, 9, 4]
# 💡 Tipp az a)-hoz: if szam not in egyedi:

# TODO: ide írd a megoldást
pass


# 41. feladat ⭐⭐⭐
# a) Forgasd balra a listát 2 lépéssel CIKLUSSAL (pop + append):
lista = [1, 2, 3, 4, 5]
#    Eredmény: [3, 4, 5, 1, 2]
#    Utána oldd meg szeleteléssel is, egy sorban!
#
# b) Írj egy legnagyobb_n(lista, n) függvényt, ami visszaadja a
#    lista n darab legnagyobb elemét csökkenő sorrendben, ÚGY,
#    hogy az eredeti lista NEM változik.
#    legnagyobb_n([5, 1, 9, 3, 7], 3)  →  [9, 7, 5]

# TODO: ide írd a megoldást
pass


# ============================================================
# 🏆 ZÁRÓ FELADAT ⭐⭐⭐ (minden téma együtt)
# ============================================================
#
# 42. feladat: JEGYKEZELŐ PROGRAM
# Készíts egy menüs programot, ami egy diák jegyeit kezeli!
#
#   jegyek = []   ← ide gyűlnek a jegyek
#
#   KÜLSŐ while: írd ki a menüt, és kérd be a választást:
#     ===== JEGYKEZELŐ =====
#     1 - Új jegy beírása
#     2 - Jegyek listázása
#     3 - Legrosszabb jegy törlése
#     4 - Statisztika
#     0 - Kilépés
#
#   1 → BELSŐ while: addig kérd a jegyet, amíg érvényes (1-5 közötti
#       egész szám) nem jön. Rossz bevitelnél: "Hibás jegy, próbáld újra!"
#       Az érvényes jegyet add a listához.
#   2 → Írd ki a jegyeket sorszámmal (enumerate):  1. jegy: 5
#       Ha üres a lista: "Még nincs jegy."
#   3 → Töröld a legkisebb jegyet (egyet), és írd ki, melyiket törölted.
#   4 → Írd ki: jegyek száma, átlag (2 tizedes), legjobb, legrosszabb,
#       és a jegyek rendezve (az eredeti lista ne változzon!).
#   0 → "Viszlát!" és kilépés.
#   Más választás → "Nincs ilyen menüpont."
#
# Kötelező függvények:
#   - menu_kiiras()             → kiírja a menüt
#   - jegy_bekerese()           → belső while-lal bekér és VISSZAADJA
#                                 az érvényes jegyet
#   - atlag(lista)              → visszaadja az átlagot
#
# 💡 Tipp: figyelj arra, hogy üres listánál a 3-as és 4-es menüpont
#    ne okozzon hibát!

# TODO: ide írd a megoldást
pass


# ============================================================
# ✅ AMIT MA GYAKOROLTUNK
# ============================================================
#
#  PRINT       sep=", "  •  end=" "  •  "=" * 30  •  \n  \t
#              f"{ar:.2f}"  •  f"{nev:<10}"  •  f"{szam:>6}"
#
#  INPUT       .strip()  •  .lower()  •  .upper()  •  .isdigit()
#              szo[0], szo[-1], szo[::-1], len(szo)
#
#  ELÁGAZÁS    beágyazott if  •  10 <= x <= 20
#              zárójelezés: a and (b or c)
#
#  CIKLUSOK    range(0, 21, 5)  •  range(5, 0, -1)
#              for betu in szoveg:  •  enumerate(lista, start=1)
#
#  FÜGGVÉNYEK  def nev(param):  •  return  •  alapértelmezett: afa=27
#              több érték: return a, b  →  x, y = fuggveny()
#              print vs return
#
#  BEÁGYAZOTT  külső while + belső while
#  WHILE       a belső számlálót a külső ciklusban nullázd!
#
#  LISTÁK      append, insert, pop, remove, extend
#              index, count, reverse, sort / sorted, copy
#              szeletelés: lista[1:4], lista[:3], lista[-3:]
#
#  Szép munka! 🎉
# ============================================================