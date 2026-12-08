#Ülesanne 1. Kordustega nimed 🔁
#Antud on loend, kus nimed korduvad.
#Koosta programm, mis väljastab nimed ilma kordusteta.

nimi = ["Rom4ik", "Misha", "Oleg", "Oleg", "Oleg", "Rom4ik", "Misha", "Sonja", "Sonja"]
unikaalsed = []
for n in nimi:
    if n not in unikaalsed:
        unikaalsed.append(n)
print(unikaalsed)





# #2. Vanused 🎂
# Koosta vanuste loend ja leia:
# suurim vanus,
# väikseim vanus,
# kogusumma,
# keskmine.

vanus = [15, 20, 16, 18, 15, 23, 16, 12, 15]
print("Suurim vanus:", max(vanus))
print("Väikseim vanus:", min(vanus))
print("Kogusumma:", sum(vanus))
keskmine = sum(vanus) / len(vanus)
print(("Keskmine vanus: {:.2f}".format(keskmine)))

# # 3. Tärnide lintdiagramm ⭐

# # Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:
arvud = [18, 19, 32, 41, 52, 12]
for arv in arvud:
    print("*" * arv)

#4. „Arvud“ 🤷‍♂️
# Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.

arvud = [4, 12, 6, 2]
suurim = max(arvud)
indeks = arvud.index(suurim)
pikkus = len(arvud)
tulemus = suurim / pikkus
arvud[indeks] = tulemus
print(arvud)

#5. Inglise täheslik
#Koosta 
#loend tähtedest: 'a', 'b', 'c', ...
#loend 'a', 'bb', 'ccc', 'dddd', ...


import string

tahed = list(string.ascii_lowercase)

korduvad = [char * i for i, char in enumerate(tahed, start=1)]

print("1. Tähed:", tahed)
print("2. Korduvad:", korduvad) 