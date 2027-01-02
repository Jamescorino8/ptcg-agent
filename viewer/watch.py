import sys
import json
import time
from pathlib import Path
from rich import box
from rich.layout import Layout
from rich.panel import Panel
from rich.live import Live
from rich.align import Align
from rich.columns import Columns
from rich.console import Group
from rich.rule import Rule

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "agent"))
from cg.api import all_attack, all_card_data

REPLAY_PATH = ROOT / "replays" / "132385008.json"

YOU_COLOR = "dodger_blue1"
OPPONENT_COLOR = "dark_orange"
MY_NAME = "James Corino"

# Bright colors are for the two players. Everything else fades back.
DIM = "grey50"  # labels and choices that weren't picked
LINE = "grey30"  # borders
CARD_WIDTH = 22
SMALL_CARD_WIDTHS = {4: 16, 5: 13}  # bench size: card width, so a full bench still fits on one row
TOTAL_PRIZES = 6

# Type number: (symbol, color)
TYPE_SYMBOLS = {
    0: ("○", "white"),  # Colorless
    1: ("♣", "green3"),  # Grass
    2: ("▲", "red1"),  # Fire
    3: ("✱", "deep_sky_blue1"),  # Water
    4: ("✦", "yellow1"),  # Lightning
    5: ("◆", "magenta"),  # Psychic
    6: ("▼", "dark_goldenrod"),  # Fighting
    7: ("●", "grey50"),  # Dark
    8: ("■", "grey74"),  # Metal
    9: ("★", "gold1"),  # Dragon
}

ENERGY_NAMES = {
    "{G}": "Grass",
    "{R}": "Fire",
    "{W}": "Water",
    "{L}": "Lightning",
    "{P}": "Psychic",
    "{F}": "Fighting",
    "{D}": "Dark",
    "{M}": "Metal",
}


def main():
    replay = load_file(REPLAY_PATH)
    frames = replay['steps'][0][0]['visualize']
    history = []
    card_names = get_card_names(frames[0])
    attack_names = get_attack_names()
    card_types = get_card_types()
    game = 1
    wins = [0, 0]
    with Live(screen=True) as live:
        for i, frame in enumerate(frames):
            game_over = False
            big_moment = False
            for log in frame['logs']:
                line = describe_log(log, replay['info']['TeamNames'], card_names, attack_names, game,
                                    frame['current']['turn'])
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
                                 attack_names, card_types)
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


def build_board(frame, team_names, history, wins, game, picked, card_names, attack_names, card_types):
    layout = Layout()
    layout.split_column(Layout(name='header', size=3), Layout(name='body'))
    layout['body'].split_row(Layout(name='left'), Layout(name='right', ratio=2))
    layout['left'].split_column(Layout(name='log', ratio=3), Layout(name='choices', ratio=2))

    you_index = team_names.index(MY_NAME)
    opponent_index = 0 if you_index == 1 else 1
    colors = [YOU_COLOR if 0 == you_index else OPPONENT_COLOR, YOU_COLOR if 1 == you_index else OPPONENT_COLOR]

    score = (f"[bold {colors[0]}]{team_names[0]}[/]  [bold white]{wins[0]} - {wins[1]}[/]  "
             f"[bold {colors[1]}]{team_names[1]}[/]")
    when = f"[{DIM}]game {game}  turn {frame['current']['turn']}[/]"
    layout['header'].update(Panel(Align.center(f"{score}   {when}"), border_style=LINE))
    layout['log'].update(build_log(history))
    layout['choices'].update(build_choices(frame, team_names, picked, card_names, attack_names))
    layout['right'].update(build_field(frame, team_names, you_index, opponent_index, card_types))
    return layout


def hp_color(hp, max_hp):
    percentage = hp / max_hp
    if percentage > 0.50:
        return "green3"
    elif percentage > 0.25:
        return "yellow1"
    return "red1"


def build_hp_bar(hp, max_hp, width):
    bar_length = max(1, round(hp / max_hp * width))
    filled = "█" * bar_length
    empty = "█" * (width - bar_length)
    return f"[{hp_color(hp, max_hp)}]{filled}[/][grey23]{empty}[/]"


def build_energy_dots(energies, width):
    if not energies:
        return f"[{DIM}]no energy[/]"
    dots = []
    for energy in energies[:(width + 1) // 2]:  # each dot takes 2 spaces
        color = TYPE_SYMBOLS.get(energy, ("●", "white"))[1]
        dots.append(f"[{color}]●[/]")
    return " ".join(dots)


def build_log(history):
    return Panel("\n".join(history[::-1]), title=f"[{DIM}]log[/]", title_align="left", border_style=LINE)


def describe_log(log, team_names, card_names, attack_names, game, turn):
    log_type = log['type']
    if log_type == "TurnStart":
        return f"[{DIM}]── turn {turn} ──[/]"

    you_index = team_names.index(MY_NAME)
    if log_type == "Result":
        who = log['result']
    else:
        who = log['playerIndex']
    color = YOU_COLOR if who == you_index else OPPONENT_COLOR
    marker = f"[{color}]▶[/]"

    if log_type == "Attack":
        # The color already shows who attacked, so only the attack's name is needed.
        described = f"[bold {color}]▶ {attack_names[log['attackId']]}[/]"
    elif log_type == "HpChange":
        change_color = "red1" if log['value'] < 0 else "green3"
        described = f"  {card_names[log['cardId']]} [bold {change_color}]{log['value']:+}[/]"
    elif log_type == "Play":
        described = f"{marker} {card_names[log['cardId']]}"
    elif log_type == "Attach":
        described = f"{marker} + {card_names[log['cardId']]}"
    elif log_type == "Evolve":
        described = f"{marker} {card_names[log['cardIdTarget']]} → {card_names[log['cardId']]}"
    elif log_type == "Result":
        described = f"[bold gold1]★ {team_names[log['result']]} wins game {game}[/]"
    else:
        described = None
    return described


def build_choices(frame, team_names, picked, card_names, attack_names):
    who = frame['current']['yourIndex']
    lines = []
    for n, option in enumerate(frame['select']['option']):
        text = describe_option(frame, option, card_names, attack_names)
        if n in picked:
            text = f"[bold white]▶ {text}[/]"
        else:
            text = f"[{DIM}]  {text}[/]"
        lines.append(text)
    color = YOU_COLOR if team_names[who] == MY_NAME else OPPONENT_COLOR
    return Panel("\n".join(lines),
                 title=f"[{color}]{team_names[who]}[/] [{DIM}]is choosing[/]",
                 title_align="left",
                 border_style=LINE)


def describe_option(frame, option, card_names, attack_names):
    who = frame['current']['yourIndex']
    hand = frame['current']['players'][who]['hand']
    text = option['type']

    if text == 'Play':
        text += f" {card_names[hand[option['index']]['id']]}"
    elif text == 'Attach':
        text += f" {card_names[hand[option['index']]['id']]}"
    elif text == 'Attack':
        text += f" {attack_names[option['attackId']]}"
    elif text == 'Card':
        text = get_option_name(frame, option, card_names)
    elif text == 'End':
        text += " turn"
    return text


def build_card(pokemon, color, card_types, active, width):
    inside = width - 4  # the space inside the border and padding
    symbol, symbol_color = TYPE_SYMBOLS.get(card_types[pokemon['id']], ("", "white"))
    hp, max_hp = pokemon['hp'], pokemon['maxHp']
    name = simplify_name(pokemon['name'])[:inside]  # a longer name would wrap and push the dots off
    built = [
        f"[bold]{name}[/]",
        f"[{hp_color(hp, max_hp)}]{hp}[/][{DIM}]/{max_hp}[/]",
        build_hp_bar(hp, max_hp, inside),
        build_energy_dots(pokemon['energies'], inside),
    ]
    return Panel("\n".join(built), width=width, height=6, title=f"[{symbol_color}]{symbol}[/]", title_align="left",
                 border_style=color if active else LINE, box=box.HEAVY if active else box.ROUNDED)


def build_row(pokemon_list, color, card_types, active=False):
    width = SMALL_CARD_WIDTHS.get(len(pokemon_list), CARD_WIDTH)
    cards = []
    for pokemon in pokemon_list:
        cards.append(build_card(pokemon, color, card_types, active, width))
    if len(cards) == 0:
        return Align.center(f"[{DIM}]empty[/]", vertical="middle", height=6)
    return Align.center(Columns(cards))


def build_info(player, player_name, color, turn):
    left = len(player['prize']) if turn > 0 else TOTAL_PRIZES  # prizes aren't dealt until turn 1
    prizes = f"[gold1]{'◆' * (TOTAL_PRIZES - left)}[/][grey37]{'◇' * left}[/]"  # gold = prizes taken
    counts = f"[{DIM}]deck {player['deckCount']}  hand {player['handCount']}[/]"
    return Align.center(f"[bold {color}]{player_name}[/]   {prizes}   {counts}")


def build_field(frame, team_names, you_index, opponent_index, card_types):
    opponent = frame['current']['players'][opponent_index]
    you = frame['current']['players'][you_index]
    stadium = frame['current']['stadium']
    stadium_name = stadium[0]['name'] if stadium else "no stadium"

    board = [
        build_info(opponent, team_names[opponent_index], OPPONENT_COLOR, frame['current']['turn']),
        build_row(opponent['bench'], OPPONENT_COLOR, card_types),
        build_row(opponent['active'], OPPONENT_COLOR, card_types, active=True),
        Rule(f"[{DIM}]{stadium_name}[/]", style=LINE),
        build_row(you['active'], YOU_COLOR, card_types, active=True),
        build_row(you['bench'], YOU_COLOR, card_types),
        build_info(you, team_names[you_index], YOU_COLOR, frame['current']['turn']),
    ]
    return Panel(Group(*board), border_style=LINE)


def simplify_name(name):
    name = name.replace("Basic ", "").replace("Teal Mask ", "")
    for symbol, word in ENERGY_NAMES.items():
        name = name.replace(symbol, word)
    return name


def get_card_names(frame):
    names = {}
    for player in frame['current']['players']:
        for card in player['deck']:
            names[card['id']] = simplify_name(card['name'])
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


def get_card_types():
    types = {}
    for card in all_card_data():
        types[card.cardId] = card.energyType
    return types


if __name__ == "__main__":
    main()
