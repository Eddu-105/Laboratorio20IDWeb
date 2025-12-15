def normalizar(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo inválido")

    datos = [float(valor) for valor in lista]

    if not datos:
        return []

    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo
        if rango == 0:
            raise ValueError("División por cero")
        resultado = []
        for valor in datos:
            resultado.append((valor - minimo) / rango)
        return resultado

    if modo == "zscore":
        cantidad = len(datos)
        suma = 0.0
        for valor in datos:
            suma += valor
        media = suma / cantidad

        suma_cuadrados = 0.0
        for valor in datos:
            diferencia = valor - media
            suma_cuadrados += diferencia ** 2
        varianza = suma_cuadrados / cantidad
        desviacion = varianza ** 0.5

        if desviacion == 0:
            raise ValueError("División por cero")

        resultado = []
        for valor in datos:
            resultado.append((valor - media) / desviacion)
        return resultado

    suma_cuadrados = 0.0
    for valor in datos:
        suma_cuadrados += valor ** 2
    norma = suma_cuadrados ** 0.5

    if norma == 0:
        raise ValueError("División por cero")

    resultado = []
    for valor in datos:
        resultado.append(valor / norma)
    return resultado

valores = [10, 20, 30]

print(normalizar(valores, "minmax"))
print(normalizar(valores, "zscore"))
print(normalizar(valores, "unit"))
print("Original:", valores)