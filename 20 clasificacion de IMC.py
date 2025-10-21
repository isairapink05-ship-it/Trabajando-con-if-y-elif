"""20. Clasificación de IMC
Solicita el peso (kg) y la altura (m) de una persona, calcula su Índice de Masa
Corporal (IMC = peso / altura²) y clasifícalo:
○ <18.5: Bajo peso
○ 18.5-24.9: Normal
○ 25-29.9: Sobrepeso
○ 30 o más: Obesidad"""

peso = float(input("Ingrese su peso en kilogramos (kg): "))
altura = float(input("Ingrese su altura en metros (m): "))
imc = peso / (altura ** 2)
print(f"Su Índice de Masa Corporal (IMC) es: {imc:.2f}")
if imc < 18.5:
    print("Clasificación: Bajo peso")
elif 18.5 <= imc <= 24.9:
    print("Clasificación: Normal")
elif 25 <= imc <= 29.9:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")