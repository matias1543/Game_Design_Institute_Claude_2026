"""GD11 ej2 — Simulación de la economía de una granja (30 días).
Reglas: cada parcela cuesta 10 de semillas al plantar y produce 25 de oro a los 3 días.
El jugador replanta todas las parcelas libres que puede pagar y compra parcelas nuevas
(150 de oro) cuando le alcanza, guardando el dinero para las semillas.
Uso: python granja.py"""


def simular(dias=30, oro=100, parcelas=10, costo_semilla=10, venta=25, crecimiento=3,
            costo_parcela=150, mantenimiento=0, costo_parcela_crece=0.0, imprimir=False):
    cultivos = []          # días restantes de cada parcela plantada
    historial = []
    for dia in range(1, dias + 1):
        # 1. cosecha
        listos = [c for c in cultivos if c <= 0]
        oro += len(listos) * venta
        cultivos = [c for c in cultivos if c > 0]
        # 2. sumidero: mantenimiento por parcela
        oro -= mantenimiento * parcelas
        # 3. plantar en parcelas libres
        libres = parcelas - len(cultivos)
        plantar = min(libres, max(0, oro) // costo_semilla)
        oro -= plantar * costo_semilla
        cultivos += [crecimiento] * plantar
        # 4. comprar parcelas (reservando semillas para plantarlas)
        while oro >= costo_parcela + costo_semilla:
            oro -= costo_parcela
            parcelas += 1
            costo_parcela = round(costo_parcela * (1 + costo_parcela_crece))
            oro -= costo_semilla
            cultivos.append(crecimiento)
        # 5. avanza el tiempo
        cultivos = [c - 1 for c in cultivos]
        historial.append((dia, oro, parcelas))
        if imprimir and dia % 5 == 0:
            print(f"  día {dia:2d}: oro = {oro:6d} | parcelas = {parcelas:4d}")
    return historial


if __name__ == "__main__":
    print("Versión original (sin sumideros):")
    h = simular(imprimir=True)
    print("\nCon sumideros (mantenimiento 2/día por parcela + parcelas 15 % más caras cada vez):")
    h2 = simular(mantenimiento=2, costo_parcela_crece=0.15, imprimir=True)
    print("\nParcelas a largo plazo (original vs. con sumideros):")
    for d in (30, 60, 90):
        a = simular(dias=d)[-1][2]
        b = simular(dias=d, mantenimiento=2, costo_parcela_crece=0.15)[-1][2]
        print(f"  día {d}: {a:4d} vs {b:3d}")
