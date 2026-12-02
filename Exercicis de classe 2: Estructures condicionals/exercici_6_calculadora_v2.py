operacio = input("Introdueix operació a realitzar (+,-,*,/): ")

if operacio != "+" and operacio != "-" and operacio != "*" and operacio != "/":
    print("Error: Operació no vàlida")
else:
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

        print("----------------------------------------------")

        print("Error: El valor introduït no és un número")
