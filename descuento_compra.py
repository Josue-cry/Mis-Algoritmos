# Programa de descuentos sencillo

compra = float(input("Ingrese el total de la compra: "))

if compra >= 100:
    descuento = compra * 0.20
elif compra >= 50:
    descuento = compra * 0.10
else:
    descuento = compra * 0.05

total = compra - descuento

print("\nResumen de compra:")
print(f"Total original: ${compra}")
print(f"Descuento aplicado: ${descuento}")
print(f"Total a pagar: ${total}")