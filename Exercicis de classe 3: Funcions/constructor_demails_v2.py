def construir_mail(nom, cognom, domini):
    mail = f"{nom}{cognom}@{domini}".lower()
    return mail

nom = input("Nom: ")
cognom = input("Cognom: ")
domini = input("Domini: ")

print("------------------------")

resultat = construir_mail(nom, cognom, domini)
print(f"e-mail: {resultat}")