from math import *


def tervita(nimi: str):
    print("Tere,", nimi + "!")

def korruta(a: float, b: float) -> float:
    """
    
    Funktsioon korrutab kaks arvu.
    a: float, esimene arv
    b: float; teine arv
    """
    return a * b

def nelinurk(laius: float, kõrgus: float) -> float:
    """
    Funktsioon arvutab nelinurga S ja P
    laius: float, nelinurga laius
    kõrgus : float, nelinurga kõrgus
    """
    if laius>0 and kõrgus>0:
        S = laius * kõrgus
        P = 2 * (laius + kõrgus)
    else: 
        S = 0
        P = 0
    return S,P
def tervita_keelega(nimi: str, keel="et"):
    """
    Funktsioon tervitab kasutajat nime ja keele järgi
    nimi: str, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikimisi "et" (eesti keel)
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}!")
    elif keel == "ru":
        print(f"Привет, {nimi}!")
    else: 
        print(f"Tere, {nimi}! (keel pole toetatud)")

#global muutuja/konstant
KAIBEMAKS=0.24
def arvuta_käibemaks(hind: float) -> float:
    """
    Funktsioon arvutab käibemaksu antud hinna põhjal
    hind: float, toote hind ilma käibemaksuta
    """
    return round(hind * KAIBEMAKS, 2)

#rekursiivne funktsioon
def faktoriaal(n: int) -> int:
    """
    Funktsioon arvutab antud arvu faktoriaali
    n: int, arv mille faktoriaali arvutame
    """
    if n == 0:
        return 1
    else:
        return n * faktoriaal(n-1)
#Iseseisev töö 
#1
def arithmetic(a: float, b: float, op: str):
    """
    Funktsioon teostab lihtsaid aritmeetilisi tehteid kahe arvuga.
    a: float, esimene arv
    b: float, teine arv
    op: str, tehte märk (+, -, *, /)
    """
    if op == "+":
         return a + b
    elif op == "-":
         return a - b
    elif op == "*":
         return a * b
    elif op == "/":
         return a / b
    else:
         return "Tundmatu tehe"

#2
def square(külg: float):
    """
    Funktsioon arvutab ruudu ümbermõõdu, pindala ja diagonaali külje pikkuse järgi.
    külg: float, ruudu külje pikkus
    """
    umbermoot = 4 * külg
    pindala = külg ** 2
    diagonaal = round(külg * sqrt(2), 2)
    return (umbermoot, pindala, diagonaal)

#5
def min_max(numbers: list):
    """
    Funktsioon, mis võtab argumendiks arvude loendi ja tagastab kaks arvu: 
    kõigepealt väikseima, siis suurima.
    numbers: list, arvude loend
    """
    return min(numbers), max(numbers)

#9
def greet(nimi: str, keel="et"):
    """
    Funktsioon tervitab inimest vastavalt valitud keelele.
    
    nimi: str, inimese nimi
    keel: str, keele kood ("et" või "en"), vaikeväärtus on "et"
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}!")
#18
def grade(punktid: int):
    """
    Funktsioon tagastab hinde punktide (0-100) alusel.
    punktid: int, saadud punktide arv
    """
    if punktid < 0:
        return "Vigased punktid"
    if punktid > 100:
        return "Vigased punktid"
    elif punktid >= 90:
        return 5
    elif punktid >= 75:
        return 4
    elif punktid >= 50:
        return 3
    else:
        return 2

#11
def bank(a, years):
  for _ in range(years):
    a = a * 1.10 
  return a