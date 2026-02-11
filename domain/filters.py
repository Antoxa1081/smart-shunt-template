from domain.models import Sample

class LowPassFilter:
    def __init__(self, alpha: float):
        self.alpha = alpha
        self.last_value = None

    def filter(self, value: float) -> float:
        # TODO: реализовать фильтрацию сенсоров
        pass
