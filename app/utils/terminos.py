from datetime import date, timedelta

FESTIVOS_COLOMBIA_2024 = [
    date(2024, 1, 1),
    date(2024, 1, 8),
    date(2024, 3, 25),
    date(2024, 3, 28),
    date(2024, 3, 29),
    date(2024, 5, 1),
    date(2024, 5, 13),
    date(2024, 6, 3),
    date(2024, 6, 10),
    date(2024, 7, 1),
    date(2024, 7, 20),
    date(2024, 8, 7),
    date(2024, 8, 19),
    date(2024, 10, 14),
    date(2024, 11, 4),
    date(2024, 11, 11),
    date(2024, 12, 8),
    date(2024, 12, 25),
]
FESTIVOS_COLOMBIA_2025 = [
    date(2025, 1, 1),
    date(2025, 1, 6),
    date(2025, 3, 24),
    date(2025, 4, 17),
    date(2025, 4, 18),
    date(2025, 5, 1),
    date(2025, 6, 2),
    date(2025, 6, 23),
    date(2025, 6, 30),
    date(2025, 7, 20),
    date(2025, 8, 7),
    date(2025, 8, 18),
    date(2025, 10, 13),
    date(2025, 11, 3),
    date(2025, 11, 17),
    date(2025, 12, 8),
    date(2025, 12, 25),
]
ALL_FESTIVOS = set(FESTIVOS_COLOMBIA_2024 + FESTIVOS_COLOMBIA_2025)


def es_dia_habil(d: date):
    return d.weekday() < 5 and d not in ALL_FESTIVOS


def calcular_fecha_vencimiento(fecha_inicio: date, dias_habiles: int) -> date:
    fecha_actual = fecha_inicio
    dias_sumados = 0
    while dias_sumados < dias_habiles:
        fecha_actual += timedelta(days=1)
        if es_dia_habil(fecha_actual):
            dias_sumados += 1
    return fecha_actual


def dias_restantes(fecha_vencimiento: date) -> int:
    hoy = date.today()
    if fecha_vencimiento < hoy:
        return 0
    dias_habiles_restantes = 0
    fecha_actual = hoy
    while fecha_actual < fecha_vencimiento:
        if es_dia_habil(fecha_actual):
            dias_habiles_restantes += 1
        fecha_actual += timedelta(days=1)
    return dias_habiles_restantes