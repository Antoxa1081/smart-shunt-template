import asyncio

from adapters.storage.sqlite_storage import SQLiteStorage
from adapters.sensor.simulator_sensor import SimulatorSensor
from app.config import load_config
from domain.energy import EnergyCalculator

async def worker():
    config = load_config()
    
    # Инициализация компонентов
    # Выбор адаптера через конфиг
    sensor = SimulatorSensor()
    calculator = EnergyCalculator()
    storage = SQLiteStorage(config.database_path)

    print(f"Smart Shunt worker started with {config.sensor_type} sensor...")
    
    while True:
        try:
            sample = sensor.read()
            if sample:
                telemetry = calculator.update(sample)
                if telemetry:
                    storage.save(telemetry)
        except Exception as e:
            print(f"Error in worker loop: {e}")
        
        await asyncio.sleep(config.sampling_rate)

if __name__ == "__main__":
    asyncio.run(worker())
