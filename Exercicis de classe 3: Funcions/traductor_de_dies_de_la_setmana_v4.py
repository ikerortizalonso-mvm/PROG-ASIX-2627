def interia_a_stringeria(dia_num):
    match dia_num:
        case 1:
            return "Dilluns"
        case 2:
            return "Dimarts"
        case 3:
            return "Dimecres"
        case 4:
            return "Dijous"
        case 5:
            return "Divendres"
        case 6:
            return "Dissabte"
        case 7:
            return "Diumenge"
        case _:
            return "Error: Dia no vàlid"

def stringeria_a_interia(dia_text):
    match dia_text.lower():
        case "dilluns":
            return 1
        case "dimarts":
            return 2
        case "dimecres":
            return 3
        case "dijous":
            return 4
        case "divendres":
            return 5
        case "dissabte":
            return 6
        case "diumenge":
            return 7
        case _:
            return "Error: Dia no vàlid"

print("1. Interià -> Stringerià (Número a Text)")
print("2. Stringerià -> Interià (Text a Número)")
opcio = input("Tria una opció (1 o 2): ")

print("----------------------------------------------")

match opcio:
    case "1":
        dia = int(input("Introdueix el dia en número (1-7): "))
        resultat = interia_a_stringeria(dia)
        print(f"Traducció: {resultat}")
    case "2":
        dia = input("Introdueix el dia en text: ")
        resultat = stringeria_a_interia(dia)
        print(f"Traducció: {resultat}")
    case _:
        print("Error: Opció no vàlida")

print("----------------------------------------------")