import pytest

from cine import calcular_total


def test_regresion_boletos_cero_o_negativos():
    with pytest.raises(ValueError):
        calcular_total("tradicional", 0)
    with pytest.raises(ValueError):
        calcular_total("tradicional", -2)


def test_regresion_redondeo_servicio():
    res = calcular_total("vip", 3)
    assert res["subtotal"] == 480.0
    assert res["servicio"] == 48.0
    assert res["total"] == 528.0