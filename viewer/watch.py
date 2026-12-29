import sys
import json
import time
from pathlib import Path
from rich.layout import Layout
from rich.panel import Panel
from rich.live import Live
from rich.align import Align

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "agent"))
from cg.api import all_attack

REPLAY_PATH = ROOT / "replays" / "132385008.json"

YOU_COLOR = "dodger_blue1"
OPPONENT_COLOR = "dark_orange"
MY_NAME = "James Corino"


def main():
    replay = load_file(REPLAY_PATH)
    frames = replay['steps'][0][0]['visualize']
    history = []
    card_names = get_card_names(frames[0])
    attack_names = get_attack_names()
    game = 1
    wins = [0, 0]
    with Live(screen=True) as live:
        for i, frame in enumerate(frames):
            game_over = False
            big_moment = False
            for log in frame['logs']:
                line = describe_log(log, replay['info']['TeamNames'], card_names, attack_names, game)
                if line is not None:
                    history.append(line)
                if log['type'] == 'Result':
                    game_over = True
                    wins[log['result']] += 1
                elif log['type'] in ('Attack', 'HpChange', 'Evolve'):
                    big_moment = True
            if i + 1 < len(frames):
                picked = frames[i + 1]['selected']
            else:
                picked = []
            layout = build_board(frame, replay['info']['TeamNames'], history, wins, game, picked, card_names,
                                 attack_names)
            live.update(layout)
            if game_over:
                time.sleep(5)
                history.clear()
                game += 1
            elif big_moment:
                time.sleep(1.5)
            else:
                time.sleep(0.15)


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


def build_board(frame, team_names, history, wins, game, picked, card_names, attack_names):
    layout = Layout()
    layout.split_column(Layout(name='header', size=3), Layout(name='body'))
    layout['body'].split_row(Layout(name='left'), Layout(name='right'))
    layout['left'].split_column(Layout(name='log'), Layout(name='choices'))
    layout['right'].split_column(Layout(name='opponent'), Layout(name='you'))

    you_index = team_names.index(MY_NAME)
    opponent_index = 0 if you_index == 1 else 1
    colors = [YOU_COLOR if 0 == you_index else OPPONENT_COLOR, YOU_COLOR if 1 == you_index else OPPONENT_COLOR]

    layout['header'].update(
        Panel(
            Align.center(
                f"[{colors[0]}]{team_names[0]} {wins[0]}[/{colors[0]}] - [{colors[1]}]{wins[1]} {team_names[1]}[/{colors[1]}] | Game {game}, Turn {frame['current']['turn']}")))
    layout['log'].update(build_log(history))
    layout['choices'].update(build_choices(frame, team_names, picked, card_names, attack_names))
    layout['opponent'].update(build_player(frame['current']['players'][opponent_index], team_names[opponent_index]))
    layout['you'].update(build_player(frame['current']['players'][you_index], team_names[you_index]))
    return layout


def build_player(player, player_name):
    built = []
    if len(player['active']):
        active = player['active'][0]
        built.append(f"Active: {active['name']} {active['hp']}/{active['maxHp']}   Energy: {len(active['energies'])}")
        built.append(build_hp_bar(active['hp'], active['maxHp']))
    else:
        built.append("Active: None")

    bench = []
    if player['bench']:
        for pokemon in player['bench']:
            bench.append(f"{pokemon['name']} {pokemon['hp']}/{pokemon['maxHp']}   Energy: {len(pokemon['energies'])}")
    else:
        bench.append("None")
    built.append("Bench:\n   " + "\n   ".join(bench))

    built.append(f"Prizes: {len(player['prize'])}   Deck: {player['deckCount']}   Hand: {player['handCount']}")

    return Panel("\n".join(built), title=player_name,
                 border_style=YOU_COLOR if player_name == MY_NAME else OPPONENT_COLOR)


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


def describe_log(log, team_names, card_names, attack_names, game):
    log_type = log['type']
    you_index = team_names.index(MY_NAME)
    if log_type == "Result":
        who = log['result']
    else:
        who = log['playerIndex']
    color = YOU_COLOR if who == you_index else OPPONENT_COLOR
    marker = f"[{color}]▶[/{color}]"

    if log_type == "Attack":
        described = f"{marker} {card_names[log['cardId']]}: {attack_names[log['attackId']]}"
    elif log_type == "HpChange":
        described = f"{marker} {card_names[log['cardId']]} {log['value']}"
    elif log_type == "Play":
        described = f"{marker} {card_names[log['cardId']]}"
    elif log_type == "Attach":
        described = f"{marker} + {card_names[log['cardId']]}"
    elif log_type == "Evolve":
        described = f"{marker} {card_names[log['cardIdTarget']]} → {card_names[log['cardId']]}"
    elif log_type == "Result":
        described = f"{marker} Game {game}: {team_names[log['result']]} Wins!"
    else:
        described = None
    return described


def build_choices(frame, team_names, picked, card_names, attack_names):
    who = frame['current']['yourIndex']
    hand = frame['current']['players'][who]['hand']

    lines = []
    for n, option in enumerate(frame['select']['option']):
        text = option['type']
        if text == 'Play':
            text += f" {hand[option['index']]['name']}"
        elif text == 'Attach':
            text += f" {hand[option['index']]['name']}"
        elif text == 'Attack':
            text += f" {attack_names[option['attackId']]}"
        elif text == 'Card':
            text = get_option_name(frame, option, card_names)
        elif text == 'End':
            text += " turn"
        if n in picked:
            text = f"> {text}"
        else:
            text = f"  {text}"
        lines.append(text)
    return Panel("\n".join(lines), title=f'Choices: {team_names[who]}')


def get_card_names(frame):
    names = {}
    for player in frame['current']['players']:
        for card in player['deck']:
            names[card['id']] = card['name']
    return names


def get_attack_names():
    names = {}
    for attack in all_attack():
        names[attack.attackId] = attack.name
    return names


def get_option_name(frame, option, card_names):
    player = option['playerIndex']
    places = {
        1: frame['select']['deck'],
        2: frame['current']['players'][player]['hand'],
        3: frame['current']['players'][player]['discard'],
        4: frame['current']['players'][player]['active'],
        5: frame['current']['players'][player]['bench'],
        12: frame['current']['looking'],
    }
    if option['area'] not in places:
        return "Prize Card"
    card = places[option['area']][option['index']]
    return card_names[card['id']]


if __name__ == "__main__":
    main()
