import random

subor = open("ucenie_sa_slovicok.txt", encoding="cp1250")
riadky = []
for riadok in subor:
    riadok = riadok.strip()
    if riadok != "":
        riadky.append(riadok)
subor.close()

slovicka = []
i = 0
while i < len(riadky) - 1:
    slovicka.append((riadky[i], riadky[i + 1]))
    i = i + 2

vyber = input("Chces zadavat slovenske (s) alebo anglicke (a) slovo? ")

pocet_chyb = 0
zostava = slovicka[:]

while len(zostava) > 0:
    random.shuffle(zostava)
    chybne = []

    for dvojica in zostava:
        slovensky = dvojica[0]
        anglicky = dvojica[1]

        if vyber == "s":
            zadanie = anglicky
            spravna_odpoved = slovensky
        else:
            zadanie = slovensky
            spravna_odpoved = anglicky

        odpoved = input(zadanie + " -> ").strip()

        if odpoved == spravna_odpoved:
            print("Spravne!")
        else:
            print("Nespravne, spravne je:", spravna_odpoved)
            pocet_chyb = pocet_chyb + 1
            chybne.append(dvojica)

    zostava = chybne

print("Hotovo! Pocet nespravnych odpovedi:", pocet_chyb)