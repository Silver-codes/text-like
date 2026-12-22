####################   2 Echo   ####################
# Echo. Fully mechanical, but the corporation loaded it with a corrupted scan of the inmate it used to be.
# It mutters half-sentences about a daughter and a court date, and sometimes hesitates mid-swing as if trying to remember
# why it’s fighting.

import random

from constants import EFFECT_TYPES
from enemies.base_enemy import Enemy
from spells import ECHO_STOMP, SPARK, Spell


class EnemyEcho(Enemy):
    name = "Echo"
    revivals = 987367281
    num_defeated = 0

    health_max = 25
    health_regen = 0

    attack_power = 4
    attack_stamina_cost = 5

    stamina_max = 25
    stamina_regen = 5

    mana_max = 10
    mana_regen = 2
    magic_power = 1.1 #is multiplied

    evasion = 0.003

    armor = 0
    defend_armor = 1
    defend_armor_duration = 1
    defend_stamina_cost = 3


    def __init__(self):
        super().__init__()
        self.defend_armor_active = 0
        self.is_stunned = False

        self.spells: list[Spell] = [ECHO_STOMP]

        self.vulnerability = {
            "normal" : 1.0,
            "fire" : 1.0,
            "ice" : 1.2,
            "electric" : 1.8,
            "bleed" : 0.3,
            "poison" : 0.3,
            "stun" : 1
        }

        self.state_effects = {effect: [0, 0] for effect in EFFECT_TYPES}

        self.actions = ["attack", "cast_spell", "defend", "rest"]
        self.action_weights = { #IMPORTANT - defines enemy behaviour, can't use 0
            "attack" : 10,
            "cast_spell" : 2,
            "defend" : 2,
            "rest" : 1
        }

        self.attack_messages = [
            "Echo slashes you for {damage} dmg.",
            "Echo lunges towards you and hits you for {damage} dmg.",
            "Echo punches you for {damage} dmg."
        ]

        self.defend_messages = [
            "Echo braces for impact. +{stamina} stamina, +{mana} energy.",
            "Echo prepares for your attack. +{stamina} stamina, +{mana} energy.",
            """Echo covers its "face". +{stamina} stamina, +{mana} energy."""
        ]

        self.rest_messages = [
            "Echo is recharging. +{stamina} stamina, +{mana} energy.",
            "Echo is regaining power. +{stamina} stamina, +{mana} energy.",
            "Echo regrets its past life. +{stamina} stamina, +{mana} energy."
        ]

        self.evade_messages = [
            "Echo steps aside and avoids your attack.",
            "Echo avoids your attack",
            "Echo reacts in time and avoids your attack."
        ]

        self.intro_sequence_texts = [ #TODO intro sequences
            """
You hear robotic movement somewhere in the darkness ahead of you. Slow clunky irregular steps,
wiring sounds, small electro-motors steadily closing in on your location.\n
Then you see it.\n
[red]A faint red light pulsing.[/red]\n
It's metallic humanoid body slowly emerges from the back of the room, lighting its way
by a small red LED in a place where eyes would normally reside.\n
Across its chestplate you read red indentet text. [bold red]Unit 7-Null[/bold red].
There's one more thing to read. Bolted to its upper left chest is a small plastic ID tag reads: Tobias Wyrick.\n
[italic]The name is human, but the thing is definitely not.[/italic]\n
As it closes the distance, you can tell it wants to fight. It wants to kill.\n
[italic]Can the thing even want something?[/italic]\n
[bold red]This isn't a fucking philosophy lesson. You need to fight for your life.[/bold red]\n""",
f"{self.name} approaches you from the darkness, looking for a fight",
f"It's that humanoid monster {self.name} again.",
f"You've seen this before, it's {self.name}. This should be over soon",
f"{self.name} appears in front of you, ready for another beating.",
f"{self.name} appears again. Who keeps putting it back together?",
"Unit 7-Null stumbles forth. [bold red]I'm getting fucking tired of fighting you![/bold red]",
"Unit 7-Null emerges. [bold red]I'll make goddamn sure you won't get back up again![/bold red]",
"Seeing Unit 7-Null again your blood starts to boil. [bold red]You're not getting back up this time![/bold red]",
        ]

        self.hesitate_messages = [
            """Echo stops halfway through its swing. "She didn't deserve..." """,
            """Echo hesitates, giving you a chance to avoid the attack. "The court date was..." """,
            """Echo doesn't finish its attack. "...but the judge ruled..." """,
            """It stops halfway through its attack. "My daughter was..." """,
            """Echo doesn't finish its attack. "... wrongfully accused." """
        ]

    def attack(self, player):
        self.stamina -= self.attack_stamina_cost
        chance_to_hesitate = random.random()
        if chance_to_hesitate < 0.25: # Echo has a 25% chance to hesitate and not connect with his attacks.
            message = random.choice(self.hesitate_messages)
            return message
        actual_damage = player.take_damage(self.attack_power)
        message = random.choice(self.attack_messages).format(damage=actual_damage)
        return message
