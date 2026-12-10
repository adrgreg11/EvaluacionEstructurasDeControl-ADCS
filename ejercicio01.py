#Escribe un programa quepida los kilometros recorridos, los litros consumidos y el precio del litro de combustible, y muestre, con dos decimales:El consumo en litros cada 100km. El coste del viaje.

kilometros = float(input("Kilómetros recorridos: "))
litros = float(input("Litros consumidos: "))
precio = float(input("Precio del litro €: "))

consumo = litros / kilometros * 100
coste = litros * precio

print(f"Consumo: {consumo:.2f} litros cada 100 km")
print(f"Coste del viaje: {coste:.2f} €")