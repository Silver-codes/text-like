TEXT_SPEED_SLOW = 0.1
TEXT_SPEED_MEDIUM = 0.065
TEXT_SPEED_FAST = 0.01

PLAYER_ATTACK_MESSAGES = [
    "You hit {enemy} for {damage} damage.",
    "You punched {enemy} for {damage} damage.",
    "You dealt {damage} damage to your enemy"
]

EFFECT_MESSAGES_PLAYER = {
    "fire": "You burn for {damage} dmg. ",
    "poison": "You are poisoned for {damage} dmg.",
    "stun": "You sare stunned.",
}

EFFECT_MESSAGES_ENEMY = {
    "fire": "{name} burns for {damage} dmg.",
    "poison": "{name} is poisoned for {damage} dmg.",
    "bleed" : "{name} bleeds for {damage} dmg.",
    "stun": "{name} is stunned.",
}

EFFECT_TYPES = ("fire", "poison", "bleed", "stun", "defend")
EFFECT_EMOJIS = {
    "fire": ":fire:",
    "poison": ":skull:",
    "bleed": ":drop_of_blood:",
    "stun": ":dizzy:",
    "defend": ":shield:",
}
OFFENSIVE_ACTIONS = {"attack", "cast_spell"} # set of offensive actions used for calculating stamina cost for enemy behaviour

LOST_BATTLE_MESSAGES = [
    "You have perished.",
    "{name} crushed you.",
    "YOU DIED",
    "You have been obliterated by {name}.",
    "You didn't stand a chance.",
    "{name} was just better.",
    "You didn't stand a chance against {name}.",
    "AGAIN?!",
    "You have been defeated.",
    "You lost.",
    "You failed.",
    "You disappointed."
]

WON_BATTLE_MESSAGES = [
    "You won.",
    "You are victorious.",
    "You defeated {name}.",
    "You outlasted {name}.",
    "{name} has been defeated.",
    "You emerged victorious.",
    "Victory is yours.",
    "You won. But at what cost?",
    "You bested {name}."
]

REVIVE_MESSAGES = [
    "You woke up again.\nYour head is pounding.\nYou will never get used to this pain.",
    "How could you lose again?\nYou open your eyes.\nYou are lying in the same dark room again.\n1st floor.\nSquare one.\nAgain.",
    "Ah shit, here we go again.",
    "No rest for the wicked.",
    "You wake up at the beginning again.\nDo you really have to do it all again?",
    "Back at the beginning.\nYou got so far this time.\nWas it all for nothing?\n...\nI bet that freak Unit-7 Null will be here again.",
]

CREEPY_MESSAGE_CHANCE = 0.002
CREEPY_MESSAGES = [
    "the camera is watching",
    "they are watching",
    "freedom is out of reach",
    "you hear distant laughter",
    "you notice a strange door",
    "how long have you been here?",
    "you don't remember",
    "you feel eyes watching"
]

### Player stats ###

PLAYER_LOW_HEALTH_THRESHOLD = 20 #at what % of health is damage taken lower
PLAYER_LOW_HEALTH_ADVANTAGE = 0.66 #damage taken when under threshold - MUST BE ABOVE 0.5

PLAYER_EVASION_MESSAGES = [
    "You evaded the attack",
    "{name} misses.",
]
