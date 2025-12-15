import numpy

def normalizar_np(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo inválido")

    datos = numpy.array(lista, dtype=float)

    if datos.size == 0:
        return []

    if modo == "minmax":
        minimo = datos.min()
        maximo = datos.max()
        rango = maximo - minimo
        if rango == 0:
            raise ValueError("División por cero")
        return ((datos - minimo) / rango).tolist()

    if modo == "zscore":
        media = datos.mean()
        desviacion = datos.std(ddof=0)
        if desviacion == 0:
            raise ValueError("División por cero")
        return ((datos - media) / desviacion).tolist()

    norma = numpy.linalg.norm(datos)
    if norma == 0:
        raise ValueError("División por cero")
    return (datos / norma).tolist()

valores = [10, 20, 30]

print(normalizar_np(valores, "minmax"))
print(normalizar_np(valores, "zscore"))
print(normalizar_np(valores, "unit"))
print("Original:", valores)