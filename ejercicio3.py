def leer_entero_mayor_igual(minimo):
    while True:
        entrada = input(f"Ingrese N (entero >= {minimo}): ").strip()
        try:
            n = int(entrada)
            if n >= minimo:
                return n
            else:
                print(f"Error: N debe ser >= {minimo}.")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def generar_espiral(n):
    matriz = [[0]*n for _ in range(n)]

    top, bottom = 0, n - 1
    left, right = 0, n - 1
    valor = 1
    maximo = n * n

    while valor <= maximo:
  
        for j in range(left, right + 1):
            if valor > maximo:
                break
            matriz[top][j] = valor
            valor += 1
        top += 1

        for i in range(top, bottom + 1):
            if valor > maximo:
                break
            matriz[i][right] = valor
            valor += 1
        right -= 1

        for j in range(right, left - 1, -1):
            if valor > maximo:
                break
            matriz[bottom][j] = valor
            valor += 1
        bottom -= 1

        for i in range(bottom, top - 1, -1):
            if valor > maximo:
                break
            matriz[i][left] = valor
            valor += 1
        left += 1

    return matriz


def imprimir_matriz(matriz):
    n = len(matriz)
    ancho = len(str(n*n))
    for fila in matriz:
        for x in fila:
            print(f"{x:{ancho}d}", end=" ")
        print()


N = leer_entero_mayor_igual(3)
matriz = generar_espiral(N)

print(f"\nMatriz espiral {N}x{N}:\n")
imprimir_matriz(matriz)