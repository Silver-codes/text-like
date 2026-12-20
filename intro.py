import random

from inquirer_textual import prompts

from clear_screen import clear_screen
from constants import (
    REVIVE_MESSAGES,
    TEXT_SPEED_FAST,
    TEXT_SPEED_MEDIUM,
    TEXT_SPEED_SLOW,
)
from write_on import write_on, write_on_by_word


def intro_sequence(player): # TODO: Different intros for different player.revival values
    clear_screen()
    if player.revivals == 0:
        text1 = "You wake up feeling like shit..."
        text2 = "Your muscles are sore and your brain is fuzzy.."
        text3 = "What the fuck just happened?"
        text4 = "The floor seems like the coldest thing you've ever felt. You get up, look around and see a bare concrete room. Behind you is a black metallic door with no handle. The door seems strangely clean and out of place."
        text5 = "As you turn back to face the room, your eyes get more used to the darkness. You see details you haven't before"
        text6 = "BLOOD"
        text7 = "There are blood stains everywhere. On the floor. On walls. Even on the ceiling."
        text8 = "As your eyes pan around the ceiling they get caught up by a dark place on the far end of the room."
        text9 = "STAIRS"
        text10 = "There are stairs on the other side of the room. That has to be your way out."

        write_on(text1, TEXT_SPEED_MEDIUM, "italic")
        write_on(text2, TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word(text3, TEXT_SPEED_SLOW, "bold red")
        print()
        write_on(text4, TEXT_SPEED_MEDIUM, "italic")
        write_on(text5, TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word(text6, TEXT_SPEED_SLOW, "bold italic red")
        print()
        write_on(text7, TEXT_SPEED_MEDIUM, "italic")
        write_on(text8, TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word(text9, TEXT_SPEED_SLOW, "bold")
        print()
        write_on(text10, TEXT_SPEED_MEDIUM, "italic")
        print()
        input(">> PRESS [ENTER] TO CONTINUE <<")

    elif player.revivals == 1:

        write_on("You regain consciousness.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on("You are too weak to open your eyes, but you feel a cold concrete floor you are lying on.", TEXT_SPEED_MEDIUM, "italic")
        write_on("The stench is almost unbearable.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on("It's all coming back to you.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word("YOU DIED.", TEXT_SPEED_SLOW, "bold red")
        write_on("Is this the afterlife?", TEXT_SPEED_SLOW, "italic red")
        print()
        write_on("You force open your eyes and look around.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word("No..", TEXT_SPEED_SLOW, "bold red")
        write_on_by_word("This isn't possible!", TEXT_SPEED_SLOW, "bold red")
        print()
        write_on("You slowly and painfully get up on your feet. You are back at the start. In the same first room, on the same first floor. The dimly lit walls are still covered in blood. You now realize some of it is yours and almost throw up.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on("How long have I been out?", TEXT_SPEED_MEDIUM, "bold red")
        print()
        write_on("You don't know what's happening, but you know you have to press on.", TEXT_SPEED_MEDIUM, "italic")
        print()
        write_on_by_word("There HAS to be an end to this.", TEXT_SPEED_SLOW, "bold red")

        print()
        input(">> PRESS [ENTER] TO CONTINUE <<")
    else:
        revival_text = random.choice(REVIVE_MESSAGES)
        write_on(revival_text, TEXT_SPEED_MEDIUM, "italic")
        print()
        input(">> PRESS [ENTER] TO CONTINUE <<")
