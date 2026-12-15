import random

subor = open("obesenec.txt", encoding="cp1250")
slova = []
for riadok in subor:
    riadok = riadok.strip()
    if riadok != "":
        slova.append(riadok)
subor.close()

slovo = random.choice(slova)
hadane = []
for pismeno in slovo:
    hadane.append(".")

pocet_chyb = 0
pouzite = []

while pocet_chyb < 10 and "." in hadane:
    print()
    print(" ".join(hadane))
    print("Pocet chyb:", pocet_chyb, "z 10")

    tip = input("Hadaj pismeno: ").strip().lower()

    if len(tip) != 1:
        print("Zadaj prave jedno pismeno.")
    elif tip in pouzite:
        print("Toto pismeno si uz skusal.")
    else:
        pouzite.append(tip)

        if tip in slovo:
            i = 0
            while i < len(slovo):
                if slovo[i] == tip:
                    hadane[i] = tip
                i = i + 1
            print("Spravne!")
        else:
            pocet_chyb = pocet_chyb + 1
            print("Toto pismeno tam nie je.")

print()
if "." not in hadane:
    print("Gratulujem, uhadol si slovo:", slovo)
else:
    print("Neuspel si. Hadane slovo bolo:", slovo)
