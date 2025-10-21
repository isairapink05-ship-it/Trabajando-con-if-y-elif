"""15. Comparación de tres longitudes
Solicita tres números que representan longitudes y determina si pueden formar un
triángulo (la suma del lado 1 y 2 debe ser mayor que el lado 3).
"""

lado1 = int(input("Ingrese la longitud del primer lado: "))
lado2 = int(input("Ingrese la longitud del segundo lado: "))
lado3 = int(input("Ingrese la longitud del tercer lado: "))

suma = lado1 + lado2
print("La suma de lado1 y lado2 es: {suma}")

if suma > lado3:
    print("Como la suma de lado1 y lado2 es mayor que lado3, PUEDE formar un triángulo (condición a+b>c cumplida).")
else:
    print("La suma de lado1 y lado2 NO es mayor que lado3; por tanto NO puede formar un triángulo según a+b>c.")

