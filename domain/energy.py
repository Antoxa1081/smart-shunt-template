from domain.models import Sample, Telemetry

class EnergyCalculator:
    def __init__(self):
        self.total_energy = 0.0
        self.last_timestamp = None

    def update(self, sample: Sample) -> Telemetry:
        # TODO: реализовать расчет мощности и накопление энергии
        pass
