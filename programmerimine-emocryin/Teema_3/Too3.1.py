# 1️. Sisestatakse 15 arvu.
# Määrata, mitu neist on täisarvud.

# for i in range(15):
#     try:
#         arv=float(input(f"{i+1}. arv: "))
#         if arv.is_integer():
#             print(f"{arv} on täisarv. ")
#     except ValueError:
#             print("Palun sisestage arv.")
#
# # #while kasutades
# i = 0
# while i < 15:
#     try:
#         arv=float(input(f"{i+1}. arv: "))
#         if arv.is_integer():
#             print(f"{arv} on täisarv. ")
#     except ValueError:
#             print("Palun sisestage arv.")
#     i += 1
#
#
# # 2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
# try:
#     A = int(input("Sisesta arv A: "))
#     summa = 0
#     for i in range(1, A + 1):
#         summa += i
#     print(f"Summa vahemikus 1 kuni {A} on {summa}.")
# except ValueError:
#     print("Palun sisestage täisarv.")
#
# # 3. Sisestatakse 8 arvu.
# # Leida nende korrutis (ainult positiivsete arvude puhul).
# korrutis = 1
# for i in range(8):
#     try:
#         arv = float(input(f"{i + 1}. arv: "))
#         if arv > 0:
#             korrutis *= arv
#     except ValueError:
#         print("Palun sisestage arv.")
# print(f"Positivsete arvude korrutis on {korrutis}.")
#
#
# # 4. Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
# for i in range(10,21):
#     print(f"{i}^2 = {i**2}")
# i = 10
# while i <= 20:
#     print(f"{i}^2 = {i**2}")
#     i += 1
#
# # 5. Arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
# # N väärtus sisestatakse klaviatuurilt.
# N = int(input("N: "))
# summa = 0
# i = 0
# while i < N:
#     arv = int(input("Sisesta arv: "))
#     if arv < 0:
#         summa += arv
#     i += 1
# print("Summa:", summa)
#
# # 6. Klaviatuurilt sisestatakse N arvu.
# # Koosta programm, mis määrab sisestatud arvude seast:
# # negatiivsete arvude arvu,
# # positiivsete arvude arvu,
# # nullide arvu.
# try:
#     N = int(input("Sisesta arvude kogus N: "))
#     negatiivsed = 0
#     positiivsed = 0
#     nullid = 0
#     for i in range(N):
#         try:
#             arv = float(input(f"{i+1}. arv: "))
#             if arv < 0:
#                 negatiivsed += 1
#             elif arv > 0:
#                 positiivsed += 1
#             else:
#                 nullid += 1
#         except ValueError:
#             print("Palun sisestage arv.")
#     print(f"Negatiivsete arvude arv: {negatiivsed}")
#     print(f"Positiivsete arvude arv: {positiivsed}")
#     print(f"Nullide arv: {nullid}")
# except ValueError:
#     print("Palun sisestage täisarv.")
#
# # 7. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].
# A = int(input("Sisesta vahemiku algus (A): "))
# B = int(input("Sisesta vahemiku lõpp (B): "))
# K = int(input("Sisesta jagaja (K): "))
# for i in range(A, B + 1):
#     if i % K == 0:
#         print(i)


# Iseseisev töö 5 ülesannet
while True:
    print("\nTee valik:")
    print("1. (13.) Leia naturaalarvud 100-st kuni 1000-ni, mis jaguvad 7-ga")
    print("2. (22.) Leia arvude 100 kuni 200 summa, mis jaguvad 17-ga")
    print("3. (16.) Väljasta diagonaaltabel 1–9")
    print("4. (25.) Leia N-st väiksemate arvude, mis ei jagu 2, 3 ega 5-ga, kogus")
    print("5. (31.) Sponge Bob praeb kotlette")
    print("0. Välju")

    valik = input("Vali tegevus: ")

    if valik == "0":
        break

    elif valik == "1":
        # (13.) Leia kõik naturaalarvud 100-st kuni 1000-ni, mis jaguvad 7-ga.
        # Arvuta ka nende arv ja summa.
        kogus = 0
        summa = 0

        for i in range(100, 1001):
            if i % 7 == 0:
                print(i)
                kogus += 1
                summa += i

        print("7-ga jaguvate arvude arv:", kogus)
        print("Nende arvude summa:", summa)
       

    elif valik == "2":
        # (22.) Leia arvude 100 kuni 200 summa, mis jagub 17-ga.
        kogus = 0
        summa = 0

        for i in range(100, 201):
            if i % 17 == 0:
                print(i)
                kogus += 1
                summa += i

        print("17-ga jaguvate arvude arv:", kogus)
        print("Nende arvude summa:", summa)
       

    elif valik == "3":
        # (16.) Väljastada diagonaalne tabel.
        for rida in range(1, 10):
            for veerg in range(1, 10):
                if rida == veerg:
                    print(rida, end=" ")
                else:
                    print(0, end=" ")
            print()
      

    elif valik == "4":
        # (25.) Leia naturaalarvude N piirini arvude kogus, mis ei jagu 2, 3 ega 5-ga.
        try:
            n = int(input("Sisesta naturaalarv N: "))
            kogus = 0

            if n < 1:
                print("N peab olema positiivne täisarv.")
            else:
                for i in range(1, n + 1):
                    if not (i % 2 == 0 or i % 3 == 0 or i % 5 == 0):
                        kogus += 1

                print("Sobivate arvude kogus:", kogus)
        except ValueError:
            print("Palun sisestage täisarv.")
   
    elif valik == "5":
        # (31.) Arvutada täis pannitäied ja viimase panni kotlettide arv.
        try:
            k = int(input("Mitu kotletti on (K): "))
            m = int(input("Mitu kotletti mahub pannile (M): "))

            if k < 0:
                print("Kotlettide kogus ei tohi olla negatiivne.")
            elif m <= 0:
                print("Ühele pannile peab mahuma vähemalt 1 kotlett.")
            else:
                tais_pannid = k // m
                jaak = k % m
                print(f"Täis pannitäisi: {tais_pannid}")
                print(f"Viimasele pannile jääb: {jaak}")
        except ValueError:
            print("Palun sisestage täisarv.")
    else:
        print("Valik puudub. Sisesta number 0–5.")
