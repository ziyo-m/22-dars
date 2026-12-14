with open("message.txt", "r") as file:
    matn = file.readlines()
with open("encrypted.txt", "w") as file:
    for qator in matn:
        yangi_matn = ""
        for harf in qator:
            if harf == " " or harf == "\n":
                yangi_matn += harf
            else:
                yangi_harf = chr((ord(harf) - ord("a") + 3) % 26 + ord("a"))
                yangi_matn += yangi_harf
        file.write(yangi_matn)