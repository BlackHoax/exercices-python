MAXTENTS = 3
tentatives = 0

while tentatives < MAXTENTS:
    tentatives += 1
    passwd = input("Entrer un mot de passe: ")

    if len(passwd) < 8:
        print("[!] Mot de passe inférieur à 8 caractères")
        continue

    containDigit = False
    for lettre in passwd:
        if lettre.isdigit():
            containDigit = True
