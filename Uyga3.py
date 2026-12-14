with open("attendance.txt", "r") as file:
    talabalar = file.readlines()
with open("warning.txt", "w") as file:
    for qator in talabalar:
        ism, dars = qator.split()
        foiz = int(dars) / 20 * 100
        if foiz < 75:
            file.write(f"{ism} {foiz}%\n")