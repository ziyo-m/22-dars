with open("marathon.txt", "r") as file:
    natijalar = file.readlines()
eng_tez = ""
eng_kichik = 1000
with open("qualified.txt", "w") as file:
    for qator in natijalar:
        ism, vaqt = qator.split()
        vaqt = int(vaqt)
        if vaqt < eng_kichik:
            eng_kichik = vaqt
            eng_tez = ism
        if vaqt < 200:
            file.write(f"{ism} {vaqt}\n")
print(f"Eng tez: {eng_tez} ({eng_kichik} daqiqa)")