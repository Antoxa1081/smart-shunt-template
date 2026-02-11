from abc import ABC, abstractmethod
from domain.models import Sample

class Sensor(ABC):
    @abstractmethod
    def read(self) -> Sample:
        """Считать одно измерение с датчика"""
        pass
