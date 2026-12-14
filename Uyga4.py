balans = 1000000
jami_kirim = 0
jami_chiqim = 0
with open("transactions.txt", "a") as file:
    amallar = file.readlines()
for qator in amallar:
    amal, summa = qator.split()
    summa = int(summa)
    if amal == "kirim":
        jami_kirim += summa
        balans += summa
    elif amal == "chiqim":
        jami_chiqim += summa
        balans -= summa
print(f"Jami kirim: {jami_kirim}")
print(f"Jami chiqim: {jami_chiqim}")
print(f"Yakuniy balans: {balans}")