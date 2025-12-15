sueldo_mensual = float(input("Ingresar sueldo mensual: "))
sueldo_anual = sueldo_mensual*14

acumulado0 = 0
acumulado1 = 0
acumulado2 = 0
acumulado3 = 0

if (sueldo_anual > 20000 and sueldo_anual <= 50000):
    acumulado1 = (sueldo_anual - 20000)*10/100
if (sueldo_anual > 50000 and sueldo_anual <= 100000):
    acumulado2 = (sueldo_anual - 50000)*20/100
    acumulado1 = 30000*10/100
if (sueldo_anual > 100000):
    acumulado3 = (sueldo_anual - 100000)*30/100
    acumulado2 = 50000*20/100
    acumulado1 = 30000*10/100

impuesto = acumulado0 + acumulado1 + acumulado2 + acumulado3

print("Sueldo anual: ", sueldo_anual)
print("El impuesto calculado es: ", impuesto)