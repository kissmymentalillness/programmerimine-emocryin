from Teema_5_Module import *
# kasutaja=input("Sisesta oma nimi: ")

# #Funktsioon tervita()
# tervita(kasutaja)
# tervita("Rom4ik")

# print(korruta(5, 10))
# korrutis=korruta(3,4)
# print(korrutis)

# arv1=float(input("Sisesta esimene arv: "))
# arv2=float(input("Sisesta teise arv: "))
# print(korruta(arv1, arv2))

arv3=float(input("Sisesta laius arv: "))
arv4=float(input("Sisesta kõrgus arv: "))
S, P = nelinurk(arv3, arv4)
print(f"Nelinuurga pindala on: {S}")
print(f"Nelinuurga perimeeter on: {P}")

nimi=input("Sisesta oma nimi: ")
tervita_keelega(nimi)

keel=(input("Vali keel (et/ru/en): "))
tervita_keelega(nimi,keel)

while True:
    try:
        hind = float(input("Sisesta toote hind ilma käibemaksuta: "))
        if hind < 0:
            print("Hind ei saa olla negatiivne. Proovi uuesti")
            continue
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")

käibemaks = arvuta_käibemaks(hind)
print(f"Toote käibemaks on: {käibemaks}")

#faktoriaal

n=faktoriaal(6)

print(n)
