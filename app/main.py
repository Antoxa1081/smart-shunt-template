import asyncio
from app.config import load_config
from adapters.simulator_sensor import SimulatorSensor
from domain.energy import EnergyCalculator
from adapters.sqlite_storage import SQLiteStorage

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
