from datetime import date

PRECIOS_PRODUCTOS: dict[str, int] = {
    "TINTO": 3000,
    "CAFE_CASA": 32000,
    "CAPUCHINO": 8500,
    "PANDEBONO": 3500,
}

UMBRAL_DESCUENTO_R3 = 20000
PORCENTAJE_DESCUENTO_R3 = 0.10
LIMITE_MAXIMO_PRODUCTO = 10


def calcular_resumen_pedido(
    items: list[dict[str, int | str]],
    hoy: date | None = None,
) -> dict[str, int]:
    _ = hoy or date.today()

    subtotal = 0
    for item in items:
        producto = str(item["producto"]).upper()
        cantidad = int(item["cantidad"])
        if cantidad > LIMITE_MAXIMO_PRODUCTO:
            raise ValueError(
                f"Cantidad excede el limite de {LIMITE_MAXIMO_PRODUCTO} unidades para {producto}"
            )
        if producto not in PRECIOS_PRODUCTOS:
            raise ValueError(f"Producto desconocido: {producto}")
        subtotal += PRECIOS_PRODUCTOS[producto] * cantidad

    descuento = int(round(subtotal * PORCENTAJE_DESCUENTO_R3)) if subtotal >= UMBRAL_DESCUENTO_R3 else 0
    total = max(0, subtotal - descuento)

    return {
        "subtotal": subtotal,
        "descuento": descuento,
        "total": total,
    }