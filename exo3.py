print("\n\nVALIDATION DE MOT DE PASSE\n")

print("\nCritères du mot de passe :")
print("- Au moins 8 caractères")
print("- Au moins un chiffre")
print("- Au moins une lettre majuscule")

# Nombre maximum de tentatives
tentatives_max = 3
tentative = 0

# Boucle pour les tentatives
# ou simplement
# while tentative < 3:
while tentative < tentatives_max:
    tentative += 1
    print(f"\nTentative {tentative}/{tentatives_max}")
    mot_de_passe = input("Entrez votre mot de passe : ")
    
    # Vérifier la longueur
    if len(mot_de_passe) < 8:
        print("Erreur : Le mot de passe doit contenir au moins 8 caractères.")
        continue
    
    # Vérifier la présence d'un chiffre
    contient_chiffre = False
    for caractere in mot_de_passe:
        if caractere.isdigit():
            contient_chiffre = True
            break
    
    if not contient_chiffre:
        print("Erreur : Le mot de passe doit contenir au moins un chiffre.")
        continue
    
    # Vérifier la présence d'une majuscule
    contient_majuscule = False
    for caractere in mot_de_passe:
        if caractere.isupper():
            contient_majuscule = True
            break
    
    if not contient_majuscule:
        print("Erreur : Le mot de passe doit contenir au moins une lettre majuscule.")
        continue
    
    # Si toutes les conditions sont remplies
    print("Mot de passe valide ! Accès autorisé.")
    break
else:
    # Si on sort de la boucle sans succès
    print("\nACCÈS BLOQUÉ : Vous avez dépassé le nombre de tentatives autorisées.")

print("=" * 60)


