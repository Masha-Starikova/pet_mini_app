from typing import Dict, Iterable
from app.models import PlayerState, FLUIDS  # FLUIDS: Iterable[str]

# Кэш: user_id -> состояние игрока
user_states: Dict[int, PlayerState] = {}

def init_player(user_id: int) -> PlayerState:
    """
    Создаёт дефолтное состояние игрока и кладёт в кэш.
    Все жидкости из FLUIDS получают стартовое значение 100.
    """
    state = PlayerState(
        user_id=user_id,
        fluids={fluid: 100 for fluid in FLUIDS},
        speed=0,
        warnings=[],
        blocked=False
    )
    user_states[user_id] = state
    return state

def get_player(user_id: int) -> PlayerState:
    """
    Возвращает состояние игрока.
    Если его ещё нет, создаёт и кэширует через init_player.
    """
    return user_states.get(user_id) or init_player(user_id)
