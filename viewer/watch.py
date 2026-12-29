import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPLAY_PATH = ROOT / "replays" / "132173968.json"


def main():
    replay = load_file(REPLAY_PATH)
    print(describe_frame(replay['info']['TeamNames'], replay['steps'][0][0]['visualize'][75]['current']))
    print(describe_frame(replay['info']['TeamNames'], replay['steps'][0][0]['visualize'][31]['current']))


def load_file(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def describe_frame(team_names, current_frame):
    frame = [f"turn {current_frame['turn']}"]
    for i, player in enumerate(current_frame['players']):
        player_frame = f"{team_names[i]}: "
        if len(player['active']):
            for j, pokemon in enumerate(player['active']):
                if len(pokemon):
                    player_frame += f"{pokemon['name']} {pokemon['hp']}/{pokemon['maxHp']}, "
        else:
            player_frame += "None, "
        player_frame += f"{len(player['prize'])} prizes"
        frame.append(player_frame)
    return " | ".join(frame)


if __name__ == "__main__":
    main()
