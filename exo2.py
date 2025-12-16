# Demander le nombre d'employés
nombre_employes = int(input("Combien d'employés voulez-vous traiter ? "))

# Liste pour stocker les informations
liste_employes = []

# Boucle pour traiter chaque employé
for i in range(nombre_employes):
    print(f"\n--- Employé {i + 1} ---")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    salaire = float(input("Salaire mensuel (en FCFA) : "))
    anciennete = int(input("Ancienneté (en années) : "))
    
    # Calculer la prime selon l'ancienneté
    if anciennete < 2:
        prime = 0
    elif anciennete >= 2 and anciennete < 5:
        prime = salaire * 0.05
    elif anciennete >= 5 and anciennete < 10:
        prime = salaire * 0.10
    else:  # Plus de 10 ans
        prime = salaire * 0.15
    
    # Calculer le salaire total
    salaire_total = salaire + prime
    
    # Stocker les informations dans la liste
    employe = {
        'nom': nom,
        'prenom': prenom,
        'anciennete': anciennete,
        'salaire': salaire,
        'prime': prime,
        'salaire_total': salaire_total
    }
    liste_employes.append(employe)

# Afficher les résultats
print("\nRÉCAPITULATIF DES SALAIRES ET PRIMES\n")

for i, employe in enumerate(liste_employes):
    print(f"\nEmployé {i + 1}:")
    print(f"  Nom complet : {employe['prenom']} {employe['nom']}")
    print(f"  Ancienneté : {employe['anciennete']} ans")
    print(f"  Salaire de base : {employe['salaire']:.2f} FCFA")
    print(f"  Prime : {employe['prime']:.2f} FCFA")
    print(f"  Salaire total : {employe['salaire_total']:.2f} FCFA")

