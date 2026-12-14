jami = 0
with open("order.txt", "r") as file:
    buyurtmalar = file.readlines()
with open("check.txt", "w") as file:
    for qator in buyurtmalar:
        nom, miqdor, narx = qator.split()
        summa = int(miqdor) * int(narx)
        jami += summa
        file.write(f"{nom} {summa}\n")
    xizmat = jami * 10 // 100
    tolov = jami + xizmat
    file.write(f"Jami {jami}\n")
    file.write(f"Xizmat haqi (10%) {xizmat}\n")
    file.write(f"To'lov {tolov}\n")