import sqlite3
from typing import List, Optional

from domain.models import Telemetry


class SQLiteStorage:
    def __init__(self, db_path: str = "shunt.db"):
        self.db_path = db_path
        # TODO: инициализация БД
        self.connection = sqlite3.connect(db_path, check_same_thread=False)
        self.create_table()

    def create_table(self):
        self.connection.execute("""
                                CREATE TABLE IF NOT EXISTS telemetry
                                (
                                    ts
                                    DATETIME
                                    DEFAULT
                                    CURRENT_TIMESTAMP,
                                    voltage
                                    REAL,
                                    current
                                    REAL,
                                    power
                                    REAL,
                                    energy REAL
                                )
                                """)

    def save(self, telemetry: Telemetry):
        print(telemetry)
        # TODO: сохранение телеметрии в БД
        pass

    def get_latest(self) -> Telemetry:
        # TODO: получение последней записи
        pass

    def get_history(self, limit: int = 100, offset: int = 0, start_ts: Optional[float] = None, end_ts: Optional[float] = None) -> List[Telemetry]:
        # TODO: получение истории записей
        pass
