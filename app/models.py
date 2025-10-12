# Pydantic-схемы и константы
from pydantic import BaseModel
from typing import Dict, List

MAX_FLUID = 100
MIN_FLUID = 0
LOW_LEVEL = 30
CRITICAL_LEVEL = {}
MAX_SPEED = 489
MIN_SPEED = 0

FLUIDS = ["Масло двигателя", "Бензин", "Антифриз"]

class PlayerState(BaseModel):
    user_id: int
    fluids: Dict[str, int]
    speed: int
    warnings: List[str]
    blocked: bool  # нельзя нажимать на педаль
