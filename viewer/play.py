import json

import watch
from rich.console import Console
from rich.columns import Columns
from watch import ROOT, build_board, describe_option, describe_log, get_card_names, get_attack_names, get_card_types
from cg.game import battle_start, battle_select, battle_finish, visualize_data
import main as my_agent

DECK_PATH = ROOT / "agent" / "deck.csv"

TEAM_NAMES = ["James", "PTCG-AGENT"]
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
    history = []
    seen = 0
    while obs['current']['result'] == -1:
        frames = json.loads(visualize_data())
        current_frame = frames[-1]
        card_names = get_card_names(frames[0])
        for new_frame in frames[seen:]:
            for log in new_frame['logs']:
                line = describe_log(log, TEAM_NAMES, card_names, attack_names, 1, new_frame['current']['turn'])
                if line is not None:
                    history.append(line)
        seen = len(frames)
        board = build_board(current_frame, TEAM_NAMES, history, [0, 0], 1, [], card_names, attack_names, card_types)
        if obs['current']['yourIndex'] == 0:
            console.clear()
            console.print(board, height=33)
            choice = ask_player(console, current_frame, card_names, attack_names)
        else:
            choice = my_agent.agent(obs)
        obs = battle_select(choice)
    battle_finish()
    result = obs['current']['result']
    if result == 2:
        print("Draw!")
    else:
        print(f"{TEAM_NAMES[result]} won!")


def ask_player(console, frame, card_names, attack_names):
    select = frame['select']
    low, high = select['minCount'], select['maxCount']
    amount = str(low) if low == high else f"{low} to {high}"
    print(f"Pick {amount}, all on one line with spaces, like: 1 2 3")
    lines = []
    for number, option in enumerate(frame['select']['option'], 1):
        lines.append(f"[bold]{number}[/] {describe_option(frame, option, card_names, attack_names)}")
    console.print(Columns(lines, padding=(0, 3), column_first=True))
    while True:
        answer = input("Your move: ")
        try:
            picks = [int(x) - 1 for x in answer.split()]
        except ValueError:
            print("Type numbers, like 2 or 1 3")
            continue
        if not low <= len(picks) <= high:
            print(f"Pick {low} to {high} cards")
            continue
        count = len(select['option'])
        if any(pick < 0 or pick >= count for pick in picks):
            print(f"Choose from 1 to {count}")
            continue
        if len(set(picks)) != len(picks):
            print("No duplicates")
            continue
        return picks


if __name__ == "__main__":
    main()
