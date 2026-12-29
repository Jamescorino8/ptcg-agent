import json
import time
from pathlib import Path
from rich.layout import Layout
from rich.panel import Panel
from rich.live import Live

ROOT = Path(__file__).resolve().parents[1]
REPLAY_PATH = ROOT / "replays" / "132173968.json"


def main():
    replay = load_file(REPLAY_PATH)
    history = []
    card_names = get_card_names(replay['steps'][0][0]['visualize'][0])
    with Live(screen=True) as live:
        for frame in replay['steps'][0][0]['visualize']:
            for log in frame['logs']:
                line = describe_log(log, replay['info']['TeamNames'], card_names)
                if line is not None:
                    history.append(line)
            layout = build_board(frame, replay['info']['TeamNames'], history)
            live.update(layout)
            time.sleep(0.5)
        time.sleep(5)


def load_file(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def describe_frame(frame, team_names):
    current = frame['current']
    described = [f"turn {current['turn']}"]
    for i, player in enumerate(current['players']):
        player_frame = f"{team_names[i]}: "
        if len(player['active']):
            active = player['active'][0]
            player_frame += f"{active['name']} {active['hp']}/{active['maxHp']}"
        else:
            player_frame += "None"
        player_frame += f", {len(player['prize'])} prizes"
        described.append(player_frame)
    return " | ".join(described)


def build_board(frame, team_names, history):
    layout = Layout()
    layout.split_row(Layout(name='left'), Layout(name='right', ratio=2))
    layout['left'].split_column(Layout(name='log'), Layout(name='choices'))
    layout['right'].split_column(Layout(name='opponent'), Layout(name='you'))

    layout['log'].update(build_log(history))
    layout['choices'].update("choices goes here")
    you_index = team_names.index('James Corino')
    opponent_index = 0 if you_index == 1 else 1
    layout['opponent'].update(build_player(frame['current']['players'][opponent_index], team_names[opponent_index]))
    layout['you'].update(build_player(frame['current']['players'][you_index], team_names[you_index]))
    return layout


def build_player(player, player_name):
    built = []
    if len(player['active']):
        active = player['active'][0]
        built.append(f"Active: {active['name']} {active['hp']}/{active['maxHp']}")
        built.append(build_hp_bar(active['hp'], active['maxHp']))
    else:
        built.append("Active: None")

    bench = []
    if player['bench']:
        for pokemon in player['bench']:
            bench.append(pokemon['name'])
    else:
        bench.append("None")
    built.append("Bench: " + ", ".join(bench))

    built.append(f"Prizes: {len(player['prize'])}   Deck: {player['deckCount']}   Hand: {player['handCount']}")

    return Panel("\n".join(built), title=player_name)


def build_hp_bar(hp, max_hp):
    MAX_BARS = 20
    percentage = hp / max_hp
    bar_length = max(1, round(percentage * MAX_BARS))

    if percentage > 0.50:
        color = "green"
    elif percentage > 0.25:
        color = "yellow"
    else:
        color = "red"

    return f"[{color}]{"█" * bar_length}{"░" * (MAX_BARS - bar_length)}[/{color}]"


def build_log(history):
    return Panel("\n".join(history[::-1]), title="Log")


def describe_log(log, team_names, card_names):
    log_type = log['type']
    if log_type == "Attack":
        described = f"{team_names[log['playerIndex']]}'s {card_names[log['cardId']]} attacks"
    elif log_type == "HpChange":
        described = f"{team_names[log['playerIndex']]}'s {card_names[log['cardId']]} takes {abs(log['value'])} damage"
    elif log_type == "Play":
        described = f"{team_names[log['playerIndex']]} plays {card_names[log['cardId']]}"
    elif log_type == "Attach":
        described = f"{team_names[log['playerIndex']]} attaches {card_names[log['cardId']]}"
    elif log_type == "Result":
        described = f"{team_names[log['result']]} Wins!"
    else:
        described = None
    return described


def get_card_names(frame):
    names = {}
    for player in frame['current']['players']:
        for card in player['deck']:
            names[card['id']] = card['name']
    return names


if __name__ == "__main__":
    main()
