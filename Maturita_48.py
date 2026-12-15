import random

priklady = []
for k in range(10):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    priklady.append((a, b, a * b))

vsetky = priklady[:]
chybovali = []
body = 0

fronta = priklady[:]

while len(fronta) > 0:
    priklad = fronta.pop(0)
    a = priklad[0]
    b = priklad[1]
    vysledok = priklad[2]

    odpoved = input(str(a) + " * " + str(b) + " = ")

    if odpoved.strip() == str(vysledok):
        print("Spravne!")
        if priklad not in chybovali:
            body = body + 1
    else:
        print("Nespravne, skus este raz neskor.")
        if priklad not in chybovali:
            chybovali.append(priklad)
        fronta.append(priklad)

print("Pocet ziskanych bodov:", body, "z 10")

subor = open("nasobilka_vystup.txt", "w", encoding="cp1250")
for priklad in vsetky:
    subor.write(str(priklad[0]) + " * " + str(priklad[1]) + " = " + str(priklad[2]) + "\n")
subor.close()