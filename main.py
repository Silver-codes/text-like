import random

from battle import battle
from enemies import ALL_ENEMIES
from intro import intro_sequence
from main_menu import main_menu
from on_death import on_death
from player import Player


def check_loss(player):
    return player.health <= 0

def main():
    main_menu()
    player = Player()
    while True:
        intro_sequence(player)
        for level in range(3):
            for sublevel in range(5):
                if check_loss(player):
                    break
                enemy = random.choice(ALL_ENEMIES)()
                stage = [level + 1, sublevel + 1] #count starts from 0, therefore + 1
                if battle(player, enemy, stage):
                    enemy.on_defeated()
                    player.refresh_end_battle()
        #On player death
        player = player.revive(on_death(player))






if __name__ == "__main__":
    main()
