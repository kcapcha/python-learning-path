name = input("Ingrese su nombre: ")
sueldo = float(input("Ingrese el sueldo: "))

comision = sueldo * 0.13

sueldo_total = sueldo + comision

round(sueldo_total, 2)

print(f"El sueldo total con comisiones de {name} es: {sueldo_total}")