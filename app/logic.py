# вся игровая логика: press, refill, alerts
from app.models import PlayerState, FLUIDS, LOW_LEVEL, CRITICAL_LEVEL, MAX_FLUID, MAX_SPEED

import random

def press_gas(player: PlayerState):
    """
    Функция обрабатывает нажатие на педаль газа:
    - тратит жидкости;
    - формирует предупреждения;
    - изменяет скорость (учитывая блокировку и пределы).
    """
    warnings = []
    if player.blocked:
        if warnings == []:
            warnings.append(f"Блок педали. Нужна заправка!")
        player.speed = max(0, player.speed - 20)
        player.warnings = warnings
        return player
    
    # расход жидкостей  "Масло двигателя", "Бензин", "Антифриз"/"oil", "fuel", "coolant"
    loss = {
        "Масло двигателя": 1,
        "Бензин": random.randint(3, 6),
        "Антифриз": 3
    }

    for fluid, value in player.fluids.items():
        player.fluids[fluid] = max(0, value - loss[fluid])
        if player.fluids[fluid] == 0:
            player.blocked = True
            warnings.append(f"Перегрев! {fluid} на нуле.")
        elif player.fluids[fluid] <= LOW_LEVEL:
            warnings.append(f"Срочно долейте {fluid}!")

    if player.speed < MAX_SPEED - 15:
        if not player.blocked:
            player.speed += random.randint(3, 15)
        else:
            if player.speed > 20:
                player.speed = max(0, player.speed - 20)
            else:
                player.speed = max(0, player.speed - 1)
    else:
        player.speed -= 16

    # if player.blocked:
    #    player.speed = 0

    # Не даём скорости уйти ниже 0 (двойная защита)
    if player.speed < 0:
        player.speed = 0

    player.warnings = warnings
    return player

def refill_fluid(player: PlayerState, fluid: str) -> PlayerState:
    """
    Дозаправка конкретной жидкости по удержанию:
    - каждый вызов добавляет +2 (процента) к выбранной жидкости;
    - уровень не превышает MAX_FLUID (обычно 100);
    - при достижении 100% добавляет предупреждение '... заправлено 100%';
    - если все жидкости > CRITICAL_LEVEL — снимает блок;
    - пересчитывает предупреждения в стиле press_gas.
    """
    warnings: list[str] = []

    # Если такой жидкости нет — ничего не делаем (молча игнорируем)
    if fluid not in player.fluids:
        player.warnings = warnings
        return player

    before = player.fluids[fluid]
    # +2 за тик удержания, но не выше MAX_FLUID
    player.fluids[fluid] = min(MAX_FLUID, before + 2)

    # Сообщение при достижении полного бака
    if player.fluids[fluid] == MAX_FLUID and before < MAX_FLUID:
        warnings.append(f"{fluid}: заправлено 100%")

    # Снятие блока, если все жидкости вышли из критической зоны
    if all(v > CRITICAL_LEVEL for v in player.fluids.values()):
        player.blocked = False

    # Пересчёт предупреждений 
    for f, value in player.fluids.items():
        if value == 0:
            warnings.append(f"Перегрев! {f} на нуле.")
        elif value <= LOW_LEVEL:
            warnings.append(f"Срочно долейте {f}!")

    player.warnings = warnings
    return player