import json
import time

import watch
from rich.console import Console
from watch import ROOT, build_board, get_card_names, get_attack_names, get_card_types
from cg.game import battle_start, battle_select, battle_finish, visualize_data
import main as my_agent

DECK_PATH = ROOT / "agent" / "deck.csv"

TEAM_NAMES = ["You", "James' AI"]
watch.MY_NAME = TEAM_NAMES[0]


def load_deck():
    deck = [int(x) for x in DECK_PATH.read_text().split()]
    return deck


def main():
    deck = load_deck()
    obs, start_data = battle_start(deck, deck)
    attack_names = get_attack_names()
    card_types = get_card_types()
    console = Console()

    while obs['current']['result'] == -1:
        frames = json.loads(visualize_data())
        card_names = get_card_names(frames[0])
        board = build_board(frames[-1], TEAM_NAMES, [], [0, 0], 1, [], card_names, attack_names, card_types)
        console.clear()
        console.print(board, height=33)
        time.sleep(0.3)
        obs = battle_select(my_agent.agent(obs))


if __name__ == "__main__":
    main()
