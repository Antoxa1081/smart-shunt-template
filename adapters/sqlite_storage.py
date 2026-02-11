import sqlite3
from domain.models import Telemetry

class SQLiteStorage:
    def __init__(self, db_path: str):
        self.db_path = db_path
        # TODO: инициализация БД

    def save(self, telemetry: Telemetry):
        # TODO: сохранение телеметрии в БД
        pass

    def get_latest(self) -> Telemetry:
        # TODO: получение последней записи
        pass
