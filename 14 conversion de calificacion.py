"""14. Conversión de calificaciones
Solicita la calificación numérica de un estudiante (0-100) y conviértela en una letra:
○ 90-100: A
○ 80-89: B
○ 70-79: C
○ 60-69: D
○ 0-59: F"""

calificacion = int(input("Ingrese la calificación numérica (0-100): "))
if 90 <= calificacion <= 100:
    letra = 'A'
    print(f"La calificación es: {letra}")
elif 80 <= calificacion < 90:
    letra = 'B' 
    print(f"La calificación es: {letra}")
elif 70 <= calificacion < 80:
    letra = 'C'
    print(f"La calificación es: {letra}")
elif 60 <= calificacion < 70:
    letra = 'D'
    print(f"La calificación es: {letra}")
elif 0 <= calificacion < 60:
    letra = 'F'
    print(f"La calificación es: {letra}")
else:
    letra = None
    print("Calificación inválida. Debe estar entre 0 y 100.")