from domain.models import Sample, Telemetry

class EnergyCalculator:
    def __init__(self):
        self.total_energy = 0.0
        self.last_timestamp = None

    def update(self, sample: Sample) -> Telemetry:
        # упрощенная телеметрия
        return Telemetry(voltage=sample.voltage, current=sample.current, energy=self.total_energy,
                         power=sample.voltage * sample.current, timestamp=sample.timestamp)