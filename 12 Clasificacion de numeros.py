"""12. Clasificación de números
Pide al usuario tres números y determina si son todos positivos, todos negativos,
mixtos o si hay ceros."""

a, b, c = map(float, input("Ingrese tres números separados por espacios: ").split())
if a > 0 and b > 0 and c > 0:
    print("Todos los números son positivos.")   
elif a < 0 and b < 0 and c < 0:
    print("Todos los números son negativos.")
elif a == 0 and b == 0 and c == 0:
    print("Los tres números son cero.")
elif a == 0 or b == 0 or c == 0:
    print("Hay al menos un cero entre los números.")
else:
    print("Los números son mixtos.")
