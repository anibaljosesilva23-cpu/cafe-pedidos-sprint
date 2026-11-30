from datetime import date
from app.calculadora import calcular_resumen_pedido
import pytest

def test_r1_pedido_simple_tinto():
    res = calcular_resumen_pedido([{"producto": "TINTO", "cantidad": 2}], hoy=date(2026, 11, 2))
    assert res == {"subtotal": 6000, "descuento": 0, "total": 6000}


def test_r2_multiples_productos():
    res = calcular_resumen_pedido(
        [
            {"producto": "TINTO", "cantidad": 2},
            {"producto": "PANDEBONO", "cantidad": 1},
        ],
        hoy=date(2026, 11, 2),
    )
    assert res == {"subtotal": 9500, "descuento": 0, "total": 9500}


def test_r3_aplica_descuento_del_10_porciento():
    res = calcular_resumen_pedido(
        [
            {"producto": "CAPUCHINO", "cantidad": 2},
            {"producto": "CAFE_CASA", "cantidad": 1},
            {"producto": "TINTO", "cantidad": 1},
        ],
        hoy=date(2026, 11, 2),
    )
    assert res == {"subtotal": 52000, "descuento": 5200, "total": 46800}


def test_r6_rechaza_mas_de_10_unidades_por_producto():
    with pytest.raises(ValueError):
        calcular_resumen_pedido(
            [{"producto": "TINTO", "cantidad": 11}],
            hoy=date(2026, 11, 2),
        )