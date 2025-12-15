salario_base =float(input("Ingrese salario base: "))
horas_extras = float(input("Ingrese horas extra: "))
pago_hora_extra = float(input("Ingrese el pago por hora extra: "))
bono = float(input("Ingrese su bono: "))
afp = float(input("Ingrese su porcentaje de afp: "))
salud = float(input("Ingrese su porcentaje de salud: "))

salario_neto = salario_base + (horas_extras * pago_hora_extra) + bono - (salario_base * afp/100) - (salario_base * salud/100)

salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono

descuentos = salario_bruto - salario_neto

print("Salario neto: ", salario_neto)
print("Salario bruto: ", salario_bruto)
print("Descuentos: ", descuentos)