#programa21
#kimberly chavez
#El volumen se calcula con la fórmula V = π * r² * h,
# Área Total = 2 * π * r² + 2 * π * r * h
radio=int(input("Inserta la medida del radio"))
altura=float(input("Inserta la medida de la altura"))
volumen=3.1416*(radio**2)*altura
area=2*3.1416*(radio**2)+2*radio*3.1416*altura
print("El volumen del cilindro es de:", volumen)
print("El area del cilindro es de:", area)