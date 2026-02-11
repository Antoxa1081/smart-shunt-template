from fastapi import APIRouter
from domain.models import Telemetry

router = APIRouter()

@router.get("/live", response_model=Telemetry)
async def get_live_data():
    # TODO: реализовать получение актуальных данных
    pass
