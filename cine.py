TARIFAS = {"tradicional": 90.0, "vip": 160.0}
COMBOS = {"palomitas": 100.0, "pareja": 200.0}


def calcular_total(
    sala: str,
    boletos: int,
    combo: str | None = None,
    combos_activos: bool = False,
) -> dict:
    if sala not in TARIFAS:
        raise ValueError("Sala invalida")
    if boletos <= 0:
        raise ValueError("Cantidad de boletos invalida")

    costo_combo = 0.0
    if combo:
        if not combos_activos:
            raise ValueError("Combos deshabilitados")
        if combo not in COMBOS:
            raise ValueError("Combo invalido")
        costo_combo = COMBOS[combo]

    subtotal = round(TARIFAS[sala] * boletos + costo_combo, 2)
    servicio = round(subtotal * 0.10, 2)
    return {
        "subtotal": subtotal,
        "servicio": servicio,
        "total": round(subtotal + servicio, 2),
    }