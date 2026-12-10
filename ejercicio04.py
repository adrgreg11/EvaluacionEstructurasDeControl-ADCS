#Escribe un programa que pida la temperatura de cada uno de los 7dias de la semana y muestre:La temperatura media, con dos decimales. La temperatura maxima y el dia (del 1 al 7) en que se dio. Si se repite, el primer dia en que aparece. Cuantos dias ha habido temperaturas bajo cero. Un mensaje segun la media: Semana fria (menos de 10Grados), Semana templada (de 10 menos de 25 Grados) o Semana calurosa (25 Grados o mas)

suma = 0
bajo_cero = 0

for dia in range(1, 8):
    temperatura = float(input(f"Temperatura del día {dia}: "))
    suma += temperatura

    if dia == 1 or temperatura > maxima:
        maxima = temperatura
        dia_maximo = dia

    if temperatura < 0:
        bajo_cero += 1

media = suma / 7

print(f"Temperatura media: {media:.2f} ºC")
print(f"Temperatura máxima: {maxima} ºC, día {dia_maximo}")
print("Días bajo cero:", bajo_cero)

if media < 10:
    print("Semana fría")
elif media < 25:
    print("Semana templada")
else:
    print("Semana calurosa")