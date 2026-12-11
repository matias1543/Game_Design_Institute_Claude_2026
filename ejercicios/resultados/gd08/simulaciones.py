"""GD08 — Cálculos exactos y simulaciones de referencia (Monte Carlo).
Uso: python simulaciones.py
Cada función calcula el valor exacto cuando es posible y lo valida con una simulación."""
import math
import random
from itertools import product
from statistics import mean, median

random.seed(42)
N = 200_000


def percentil(datos, p):
    d = sorted(datos)
    return d[min(len(d) - 1, int(p / 100 * len(d)))]


# ---------------------------------------------------------------- Ejercicio 1
def ej1():
    print("== Ejercicio 1: probabilidades básicas")
    p_a = 1 - (5 / 6) ** 4
    print(f"a) Al menos un 6 en 4 tiradas: {p_a:.4f}")
    sumas2 = [a + b for a, b in product(range(1, 7), repeat=2)]
    print(f"b) 2d6 = 7: {sumas2.count(7)}/36 = {sumas2.count(7) / 36:.4f} | "
          f"2d6 >= 10: {sum(s >= 10 for s in sumas2)}/36 = {sum(s >= 10 for s in sumas2) / 36:.4f}")
    sumas3 = [sum(t) for t in product(range(1, 7), repeat=3)]
    print(f"c) 3d6 >= 15: {sum(s >= 15 for s in sumas3)}/216 = {sum(s >= 15 for s in sumas3) / 216:.4f}")
    print(f"d) 1d20 >= 15: {6 / 20:.4f}")
    for q in (0.5, 0.9):
        n = math.ceil(math.log(1 - q) / math.log(0.95))
        print(f"e) Drop 5 %: cofres para {q:.0%} de chance de al menos uno: {n} "
              f"(con {n} cofres: {1 - 0.95 ** n:.4f})")
    p_f = 1 - (14 / 20) ** 2
    sim = sum(max(random.randint(1, 20), random.randint(1, 20)) >= 15 for _ in range(N)) / N
    print(f"f) Ventaja (2d20, el mayor) >= 15: {p_f:.4f} (simulado {sim:.4f})")


# ---------------------------------------------------------------- Ejercicio 2
ARMAS = {
    "A (20 dmg, 100 %)": [(0, 0.0), (20, 1.0)],
    "B (40 dmg, 50 %)": [(0, 0.5), (40, 0.5)],
    "C (18 dmg, 90 %, 25 % crit x2)": [(0, 0.10), (18, 0.90 * 0.75), (36, 0.90 * 0.25)],
}


def ej2():
    print("\n== Ejercicio 2: valor esperado y varianza")
    for nombre, dist in ARMAS.items():
        ev = sum(v * p for v, p in dist)
        var = sum(v * v * p for v, p in dist) - ev ** 2
        # probabilidad de matar a un enemigo de 40 de vida en 2 ataques (exacta, enumerando)
        p_kill = sum(p1 * p2 for (v1, p1), (v2, p2) in product(dist, repeat=2) if v1 + v2 >= 40)
        print(f"{nombre}: EV = {ev:.2f} | varianza = {var:.2f} | desvío = {math.sqrt(var):.2f} "
              f"| P(matar 40 HP en 2 ataques) = {p_kill:.4f}")


# ---------------------------------------------------------------- Ejercicio 3
def ej3():
    print("\n== Ejercicio 3: curvas de experiencia (XP para pasar del nivel n-1 al n)")
    curvas = {
        "lineal 100·n": lambda n: 100 * n,
        "cuadrática 50·n²": lambda n: 50 * n ** 2,
        "exponencial 100·1,25^(n-1)": lambda n: 100 * 1.25 ** (n - 1),
    }
    xp_hora = 1000
    for nombre, f in curvas.items():
        t10 = sum(f(n) for n in range(2, 11))
        t20 = sum(f(n) for n in range(2, 21))
        print(f"{nombre}: total nivel 10 = {t10:,.0f} XP ({t10 / xp_hora:.1f} h) | "
              f"nivel 20 = {t20:,.0f} XP ({t20 / xp_hora:.1f} h) | "
              f"nivel 20→21 cuesta {f(21):,.0f} XP ({f(21) / xp_hora * 60:.0f} min)")


# ---------------------------------------------------------------- Ejercicio 4
def intentos_sin_pity(p):
    n = 1
    while random.random() >= p:
        n += 1
    return n


def intentos_con_pity(p, tope):
    n = 1
    while n < tope and random.random() >= p:
        n += 1
    return n


def shuffle_bag(tam, rares=1):
    """Devuelve una lista larga de esperas entre rarezas usando bolsas consecutivas."""
    esperas, contador = [], 0
    for _ in range(N // tam):
        bolsa = [1] * rares + [0] * (tam - rares)
        random.shuffle(bolsa)
        for x in bolsa:
            contador += 1
            if x:
                esperas.append(contador)
                contador = 0
    return esperas


def ej4():
    print("\n== Ejercicio 4: Monte Carlo — objeto raro con 10 %")
    p, tope = 0.10, 15
    exacto_sin = 1 / p
    exacto_con = sum(k * (1 - p) ** (k - 1) * p for k in range(1, tope)) + tope * (1 - p) ** (tope - 1)
    for nombre, datos, exacto in (
        ("Sin pity", [intentos_sin_pity(p) for _ in range(N)], exacto_sin),
        (f"Con pity en {tope}", [intentos_con_pity(p, tope) for _ in range(N)], exacto_con),
        ("Shuffle bag de 10", shuffle_bag(10), 10.0),
    ):
        print(f"{nombre}: promedio = {mean(datos):.2f} (exacto {exacto:.2f}) | mediana = {median(datos):.0f} "
              f"| p90 = {percentil(datos, 90)} | p99 = {percentil(datos, 99)} | máximo = {max(datos)}")


# ---------------------------------------------------------------- GD06 y GD10 (cálculos usados en otras materias)
def salto():
    print("\n== GD06: salto parametrizado")
    for h, t in ((3, 0.4), (4, 0.35)):
        g, v0 = 2 * h / t ** 2, 2 * h / t
        print(f"altura {h}, ápice en {t} s → gravedad = {g:.2f}, velocidad inicial = {v0:.2f}")
    h, t, factor, vx = 3, 0.4, 1.5, 8
    g = 2 * h / t ** 2
    t_caida = math.sqrt(2 * h / (g * factor))
    print(f"gravedad de caída x{factor} → caída {t_caida:.3f} s, tiempo en el aire {t + t_caida:.3f} s, "
          f"distancia horizontal a {vx} u/s = {(t + t_caida) * vx:.2f} u")


def curva_xp_por_tiempo():
    print("\n== GD10: curva de XP a·n^k con nivel 10 a las 3 h y nivel 20 a las 12 h (600 XP/h)")
    def total(a, k, L):
        return sum(a * n ** k for n in range(2, L + 1))
    lo, hi = 0.0, 5.0
    for _ in range(100):  # bisección sobre k para que total(20)/total(10) = 4
        k = (lo + hi) / 2
        if total(1, k, 20) / total(1, k, 10) < 4:
            lo = k
        else:
            hi = k
    a = 3 * 600 / total(1, k, 10)
    print(f"k = {k:.4f}, a = {a:.4f} → total nivel 10 = {total(a, k, 10):.0f} XP "
          f"({total(a, k, 10) / 600:.2f} h), nivel 20 = {total(a, k, 20):.0f} XP ({total(a, k, 20) / 600:.2f} h)")
    print("XP por nivel:", ", ".join(f"{n}:{a * n ** k:.0f}" for n in (2, 5, 10, 15, 20)))


if __name__ == "__main__":
    ej1(); ej2(); ej3(); ej4(); salto(); curva_xp_por_tiempo()
