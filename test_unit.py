import pytest

from cine import calcular_total


def test_calculo_basico():
    assert calcular_total("tradicional", 2)["total"] == pytest.approx(198.0)


def test_sala_invalida():
    with pytest.raises(ValueError):
        calcular_total("imax", 1)


def test_combo_deshabilitado():
    with pytest.raises(ValueError):
        calcular_total("vip", 1, combo="palomitas", combos_activos=False)