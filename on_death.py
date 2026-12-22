import random
import time

from inquirer_textual.common.Choice import Choice
from inquirer_textual.common.PromptSettings import PromptSettings
from inquirer_textual.InquirerApp import InquirerApp
from inquirer_textual.widgets.InquirerSelect import InquirerSelect
from rich import box
from rich.console import Console
from rich.table import Table

from clear_screen import clear_screen
from constants import TEXT_SPEED_MEDIUM
from player import Player
from upgrades.plus_stat_upgrade import MANA_BOOST1, MANA_BOOST2
from write_on import write_on


#removing ? from menu
class NoQuestionApp(InquirerApp):
    CSS = "Prompt { display: none; }"


def select_menu(choices, settings=PromptSettings()):
    app = NoQuestionApp(theme=settings.theme)
    app.widget = InquirerSelect('', choices, mandatory=settings.mandatory)
    return app.run_with_settings(settings)


def choose_cards(player):
    cards = random.sample(player.upgrades, min(3, len(player.upgrades)))
    cards += [cards[0]] * (3 - len(cards))
    return cards


def on_death(player: Player):
    if player.upgrades != []:
        card1, card2, card3 = choose_cards(player)

        while True:
            clear_screen()
            console = Console()
            table = Table(title="You died. You get to keep one. Choose wisely.", box= None, safe_box=True, padding=(0,8), expand= True, title_justify="center")
            table.add_column(justify="center", style=card1.card_color, header_style=card1.card_color, ratio=1)

            table.add_column(justify="center", style=card2.card_color, header_style=card2.card_color, ratio=1)

            table.add_column(justify="center", style=card3.card_color, header_style=card3.card_color, ratio=1)
            table.add_row(card1.name, card2.name, card3.name, style="bold")
            table.add_row(card1.card_type, card2.card_type, card3.card_type)
            table.add_row()
            table.add_row(card1.description, card2.description, card3.description)

            console.print(table)
            print()


            result = select_menu([
                                Choice(card1.name, data="card1"),
                                Choice(card2.name, data="card2"),
                                Choice(card3.name, data="card3"),
                                Choice("I don't want any", data="exit")],
                                    settings=PromptSettings(mandatory=False))

            #Exit
            if result is None or result.value.data == "exit":
                confirm = select_menu([
                                    Choice('Yes', data="yes"),
                                    Choice('No', data="no")],
                                        settings=PromptSettings(mandatory=False))
                if confirm.value.data == "yes":
                    kept_upgrade = None
                    break
                elif confirm.value.data == "no":
                    continue


            #Card selection
            if result.value.data == "card1":
                console.print(card1.pick_up(player), style=f"bold {card1.card_color}")
                kept_upgrade = card1
                print()
                input(">> PRESS [ENTER] TO CONTINUE <<")
                break

            if result.value.data == "card2":
                console.print(card2.pick_up(player), style=f"bold {card2.card_color}")
                kept_upgrade = card2
                print()
                input(">> PRESS [ENTER] TO CONTINUE <<")
                break

            if result.value.data == "card3":
                console.print(card3.pick_up(player), style=f"bold {card3.card_color}")
                kept_upgrade = card3
                print()
                input(">> PRESS [ENTER] TO CONTINUE <<")
                break


    else:
        clear_screen()
        write_on("You have nothing to keep.", TEXT_SPEED_MEDIUM, "italic")
        kept_upgrade = None
        print()
        input(">> PRESS [ENTER] TO CONTINUE <<")

    return kept_upgrade


if __name__ == "__main__":
    from player import Player
    player = Player()
    # player.upgrades.append(MANA_BOOST1)
    # player.upgrades.append(MANA_BOOST2)
    on_death(player)
