import random
from datetime import datetime

from domain.models import Sample
from ports.sensor import Sensor

class SimulatorSensor(Sensor):
    def __init__(self, voltage_range=(12, 13), current_range=(-80, 10.0)):
        self.voltage_range = voltage_range
        self.current_range = current_range

    def read(self) -> Sample:
        random_voltage = random.uniform(*self.voltage_range)
        random_current = random.uniform(*self.current_range)
        sample = Sample(voltage=random_voltage, current=random_current, timestamp=datetime.now().timestamp())
        return sample