operacio = input("Introdueix operació a realitzar (+,-,*,/): ")
num1 = float(input("Introdueix el primer nº: "))
num2 = float(input("Introdueix el segon nº: "))

print("----------------------------------------------")

match operacio:
    case "+":
        resultat = num1 + num2
        print(f"{num1} + {num2} = {resultat}")
    case "-":
        resultat = num1 - num2
        print(f"{num1} - {num2} = {resultat}")
    case "*":
        resultat = num1 * num2
        print(f"{num1} * {num2} = {resultat}")
    case "/":
        if num2 != 0:
            resultat = num1 / num2
            print(f"{num1} / {num2} = {resultat}")
        else:
            print("Error: No es pot dividir per 0")
    case _:
        print("Operació no vàlida")

print("----------------------------------------------")
