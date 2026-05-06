#Precio base mensual: $30.000
#Pide meses contratados y tipo de plan (1=básico, 2=estándar, 3=premium).

#Descuento mensualidad:
#• ≥ 6 meses Y plan 1 o 2 → 15%
#• ≥ 6 meses Y plan 3 → 25%
#• 3-5 meses Y cualquier plan → 8%
#• < 3 meses → sin descuento

#Descuento adicional en inscripción ($10.000):
#• Si plan 2 o 3 → 50% inscripción
#• Si además meses ≥ 6 → gratis
#Muestra mensualidad final e inscripción final.

print("========================PLAN GYM========================\n")

print("Tipos de planes a contratar\n")
print(" 1) Básico")
print(" 2) Estándar")
print(" 3) Premium\n")

PRECIO_BASE = 30000
INSCRIPCION = 10000

meses = int(input("Meses contratados: "))
plan = int(input("Tipo de plan (1/2/3): "))

total_mensualidad = PRECIO_BASE * meses

if meses >= 6 and (plan == 1 or plan == 2):
    descuento_mensualidad = total_mensualidad * 0.15

elif meses >= 6 and plan == 3:
    descuento_mensualidad = total_mensualidad * 0.25

elif 3 <= meses <= 5:  
    descuento_mensualidad = total_mensualidad * 0.08

else:
    descuento_mensualidad = 0

mensualidad_final = total_mensualidad - descuento_mensualidad

if plan == 2 or plan == 3:
    if meses >= 6:
        inscripcion_final = 0
    else:
        inscripcion_final = INSCRIPCION * 0.5
else:
    inscripcion_final = INSCRIPCION

print(f"Mensualidad final: ${mensualidad_final:,.0f}".replace(",", "."))
print(f"Inscripción final: ${inscripcion_final:,.0f}".replace(",", "."))

print("========================================================\n")