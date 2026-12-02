stock = int(input("Stock inicial: "))

# Inicializamos ventas y stock final en 0 por si se agotan antes del cliente 3
venta1 = 0
venta2 = 0
venta3 = 0
opera3 = stock

if stock > 0:
    client1 = int(input("Compra client 1: "))
    if client1 <= stock:
        opera1 = stock - client1
        venta1 = -client1
        print("Queden", opera1, "pocions")
    else:
        print("Només li puc vendre", stock, "unitats")
        venta1 = -stock
        opera1 = 0

    if opera1 == 0:
        print("Pocions exhaurides. Torni demà")
        opera3 = 0
    else:
        client2 = int(input("Compra client 2: "))
        if client2 <= opera1:
            opera2 = opera1 - client2
            venta2 = -client2
            print("Queden", opera2, "pocions")
        else:
            print("Només li puc vendre", opera1, "unitats")
            venta2 = -opera1
            opera2 = 0

        if opera2 == 0:
            print("Pocions exhaurides. Torni demà")
            opera3 = 0
        else:
            client3 = int(input("Compra client 3: "))
            if client3 <= opera2:
                opera3 = opera2 - client3
                venta3 = -client3
                print("Queden", opera3, "pocions")
            else:
                print("Només li puc vendre", opera2, "unitats")
                venta3 = -opera2
                opera3 = 0

            if opera3 == 0:
                print("Pocions exhaurides. Torni demà")
else:
    print("Pocions exhaurides. Torni demà")

print("Stock inicial:", stock)
print("------------------------")
print("Compra client 1:", venta1)
print("Compra client 2:", venta2)
print("Compra client 3:", venta3)
print("------------------------")
print("Stock al final del dia:", opera3, "pocions")
