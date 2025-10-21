"""11. Cálculo de impuestos
Pide al usuario su salario mensual y aplica los siguientes impuestos:
○ Menos de 10,000: 0%
○ Entre 10,000 y 30,000: 10%
○ Más de 30,000: 20%"""

salario = int(input("Ingrese su salario mensual: "))
if salario < 10000:
    impuesto = 0
    print("No se aplica ningún impuesto.")
elif 10000 <= salario <= 30000:
    impuesto = salario * 10
    print("salario con 10% de impuesto aplicado es:", salario - impuesto)
else :
    impuesto = salario * 20
    print("salario con 20% de impuesto aplicado es:", salario - impuesto)

    salario_final = salario - impuesto
