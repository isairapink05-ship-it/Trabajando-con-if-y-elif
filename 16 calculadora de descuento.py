"""16. Calculadora de descuentos
Solicita el precio de un producto y aplica descuentos según el monto:
○ Menos de $50: sin descuento
○ Entre $50 y $100: 5%
○ Más de $100: 10%
"""

precio = float(input("Ingrese el precio del producto: "))
if precio < 50:
    descuento = 0.0
    precio_final = precio
    print("No se aplica ningún descuento. Precio final es:", f"{precio_final:.2f}")
elif 50 <= precio <= 100:
    descuento = precio * 0.05
    precio_final = precio - descuento
    print("Precio con 5% de descuento aplicado es:", f"{precio_final:.2f}")
else:
    descuento = precio * 0.10
    precio_final = precio - descuento
    print("Precio con 10% de descuento aplicado es:", f"{precio_final:.2f}")
