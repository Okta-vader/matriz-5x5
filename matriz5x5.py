matriz = [[0 for _ in range(5)] for _ in range(5)]

print("-"*41)
print(" LLENE LOS VALORES PARA LA MATRIZ 5 x 5")
print("-"*41)
print()

for i in range(5):
    for j in range(5):
        valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
        matriz[i][j] = valor

print("\nMATRIZ INGRESADA:")
print()

for i in range(5):
    for j in range(5):
        print(f" [{i}][{j}] - {matriz[i][j]}", end="\t")        
    print()
        
print("\n")