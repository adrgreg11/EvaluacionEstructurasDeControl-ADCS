#Escribe un programa que pida una contraseña hasta que sea correcta (la contraseña es python2026), con un maximo de 3 intentos:si es incorrecta, debe indicar cuantos intentos quedan. Si es cierta, debe mostrar "acceso concedido" y en cuantos intentos. Si se agotan los intentos, debe mostar "cuenta bloqueada".

contraseña_correcta = "python2026"
acertada = False

for intento in range(1, 4):
    contraseña = input("Contraseña: ")

    if contraseña == contraseña_correcta:
        print("Acceso concedido en", intento, "intentos.")
        acertada = True
        break
    elif intento < 3:
        print("Contraseña incorrecta. Te quedan", 3 - intento, "intentos.")

if not acertada:
    print("Cuenta bloqueada.")