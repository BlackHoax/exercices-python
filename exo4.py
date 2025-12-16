print("\n\n" + "=" * 60)
print("EXERCICE 4: SIMULATION DE DISTRIBUTEUR AUTOMATIQUE")
print("=" * 60)

# Solde initial
solde = 0

# Boucle principale du menu
while True:
    print("\n" + "-" * 40)
    print("MENU ATM")
    print("-" * 40)
    print("1. Vérifier le solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Quitter")
    print("-" * 40)
    
    choix = input("Choisissez une option (1-4) : ")
    
    if choix == "1":
        # Vérifier le solde
        print(f"\nVotre solde actuel est : {solde:.2f} FCFA")
    
    elif choix == "2":
        # Dépôt
        montant = float(input("\nEntrez le montant à déposer : "))
        if montant > 0:
            solde += montant
            print(f"Dépôt réussi de {montant:.2f} FCFA")
            print(f"Nouveau solde : {solde:.2f} FCFA")
        else:
            print("Erreur : Le montant doit être positif.")
    
    elif choix == "3":
        # Retrait
        montant = float(input("\nEntrez le montant à retirer : "))
        if montant > 0:
            if montant <= solde:
                solde -= montant
                print(f"Retrait réussi de {montant:.2f} FCFA")
                print(f"Nouveau solde : {solde:.2f} FCFA")
            else:
                print(f"Erreur : Solde insuffisant. Votre solde est de {solde:.2f} FCFA")
        else:
            print("Erreur : Le montant doit être positif.")
    
    elif choix == "4":
        # Quitter
        print("\nMerci d'avoir utilisé notre ATM. Au revoir !")
        break
    
    else:
        print("\nErreur : Option invalide. Veuillez choisir entre 1 et 4.")

print("=" * 60)