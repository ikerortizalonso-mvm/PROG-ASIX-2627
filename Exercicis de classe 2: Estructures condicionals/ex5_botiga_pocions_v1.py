stock = int(input("Stock inicial: "))

client1 = int(input("Compra client 1: "))
if client1 <= stock:
    opera1 = stock - client1
    venta1 = -client1
    print("Queden", opera1, "pocions")
else:
    print("No hi ha prou stock per al client 1")
    opera1 = stock
    venta1 = 0

client2 = int(input("Compra client 2: "))
if client2 <= opera1:
    opera2 = opera1 - client2
    venta2 = -client2
    print("Queden", opera2, "pocions")
else:
    print("No hi ha prou stock per al client 2")
    opera2 = opera1
    venta2 = 0

client3 = int(input("Compra client 3: "))
if client3 <= opera2:
    opera3 = opera2 - client3
    venta3 = -client3
    print("Queden", opera3, "pocions")
else:
    print("No hi ha prou stock per al client 3")
    opera3 = opera2
    venta3 = 0

print("Stock inicial:", stock)
print("------------------------")
print("Compra client 1:", venta1)
print("Compra client 2:", venta2)
print("Compra client 3:", venta3)
print("------------------------")
print("Stock al final del dia:", opera3, "pocions")
