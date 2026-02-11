import csv
from domain.models import Sample
from ports.sensor import Sensor

class CSVSensor(Sensor):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def read(self) -> Sample:
        # TODO: реализовать чтение из CSV файла
        pass
