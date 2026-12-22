import random

from battle import battle
from card_roulette import card_roulette
from enemies import ALL_ENEMIES
from intro import intro_sequence
from main_menu import main_menu
from on_death import on_death
from player import Player


def check_loss(player):
    return player.health <= 0

def choose_battle_or_roullette(num_fights_in_sublevel): # guarantees at least 1 roullete in sublevel, TODO could use improvements
    chance = random.random()
    chance += num_fights_in_sublevel * 0.2
    if chance > 0.5:
        return "roulette"
    return "battle"

def main():
    main_menu()
    player = Player()
    while True:
        #intro_sequence(player)
        for level in range(3):
            num_fights_in_sublevel = 0
            for sublevel in range(5):
                if check_loss(player):
                    break
                stage = [level + 1, sublevel + 1] #count starts from 0, therefore + 1
                if choose_battle_or_roullette(num_fights_in_sublevel) == "battle":
                    enemy = random.choice(ALL_ENEMIES)()
                    if battle(player, enemy, stage):
                        num_fights_in_sublevel += 1
                        enemy.on_defeated()
                        player.refresh_end_battle()
                else:
                    card_roulette(player, stage)
                    player.refresh_end_battle()
        if check_loss(player):
            break
        #On player death
        player = player.revive(on_death(player))
    print ("You won.")
    input(">> PRESS [ENTER] TO FEEL VICTORIOUS <<")





if __name__ == "__main__":
    main()
