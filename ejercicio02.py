#Una tienda en linea cobra 4,95 de gastos de envio, salvo en dos casos en los que el envio es gratis: si el cliente es premium o si la compra es de 50 o mas. Escribe un programa que pida el inporte de la compra y si el cliente es premium (S/N), y muestre los gastos de envio y el total a pagar. si el inporte es negativo o los gastos de envio y el total a pagar

compra = float(input("Importe de la compra: "))
premium = input("¿El cliente es premium? (S/N): ")

if compra < 0 or premium not in ("S", "N"):
    print("Error")
else:
    if premium == "S" or compra >= 50:
        envio = 0
    else:
        envio = 4.95

    print(f"Gastos de envío: {envio:.2f} €")
    print(f"Total a pagar: {compra + envio:.2f} €")