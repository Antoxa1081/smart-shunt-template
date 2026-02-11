import random
import time
from domain.models import Sample
from ports.sensor import Sensor

class SimulatorSensor(Sensor):
    def __init__(self, voltage_range=(12.0, 14.8), current_range=(0.0, 50.0)):
        self.voltage_range = voltage_range
        self.current_range = current_range

    def read(self) -> Sample:
        # TODO: реализовать генерацию случайных данных
        pass
