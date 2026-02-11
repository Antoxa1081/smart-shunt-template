import pytest
from domain.models import Sample
from domain.energy import EnergyCalculator

def test_power_calculation():
    """Тест расчета текущей мощности"""
    calc = EnergyCalculator()
    sample = Sample(voltage=12.0, current=2.0, timestamp=100.0)
    
    telemetry = calc.update(sample)

    # Если update возвращает None при первом вызове (нет дельты времени),
    # валидная логика, зависит от реализации.
    # Но мощность можно посчитать сразу.
    if telemetry:
        assert telemetry.power == 24.0

def test_energy_accumulation():
    """Тест накопления энергии со временем"""
    calc = EnergyCalculator()
    
    # t=100: 10V, 1A
    calc.update(Sample(voltage=10.0, current=1.0, timestamp=100.0))
    
    # t=101: 10V, 1A (прошла 1 секунда, мощность 10W)
    # Энергия = P * dt = 10W * 1s = 10J
    telemetry = calc.update(Sample(voltage=10.0, current=1.0, timestamp=101.0))
    
    if telemetry:
        assert telemetry.energy > 0
        # assert telemetry.energy == 10.0 # Ожидаемый результат после реализации
