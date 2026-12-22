from .base_enemy import Enemy
from .echo import EnemyEcho
from .unit7 import EnemyUnit7

ALL_ENEMIES = [
    EnemyUnit7,
    EnemyEcho
]

ENEMIES_IN_LEVELS = {
    1 : [EnemyUnit7, EnemyEcho],
    2 : [EnemyUnit7],
    3 : [EnemyUnit7]

}
