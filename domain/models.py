from dataclasses import dataclass, field
import time

@dataclass
class Sample:
    voltage: float
    current: float
    timestamp: float = field(default_factory=time.time)

@dataclass
class Telemetry:
    voltage: float
    current: float
    power: float
    energy: float
    timestamp: float = field(default_factory=time.time)
