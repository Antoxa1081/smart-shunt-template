import os
from dataclasses import dataclass

@dataclass
class Config:
    database_path: str = os.getenv("DB_PATH", "shunt_lab2.db")
    sensor_type: str = os.getenv("SENSOR_TYPE", "simulator")
    sampling_rate: float = float(os.getenv("SAMPLING_RATE", "1.0"))

def load_config() -> Config:
    return Config()
