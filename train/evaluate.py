"""Measure an agent's win rate against the frozen random agent.

Usage:
    python train/evaluate.py            # 1,000 games (the standard test)
    python train/evaluate.py 20         # quick check
    python train/evaluate.py 1000 --baseline   # random vs random (fairness check)

Seats alternate every game: the tested agent is player 0 in even games and
player 1 in odd games, so neither side gets the first-seat advantage.
"""
import argparse
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT_DIR = ROOT / "agent"
sys.path.insert(0, str(AGENT_DIR))  # so `cg` and `main` can be imported

import main as my_agent  # noqa: E402
import random_agent  # noqa: E402  (lives next to this file in train/)
from cg.game import battle_finish, battle_select, battle_start  # noqa: E402

MAX_DECISIONS = 5000  # safety cap so a stuck game can't hang the run


def load_deck() -> list[int]:
    """Read the 60 card IDs from agent/deck.csv."""
    lines = (AGENT_DIR / "deck.csv").read_text().split()
    deck = [int(x) for x in lines]
    if len(deck) != 60:
        raise ValueError(f"deck.csv has {len(deck)} cards, expected 60")
    return deck


def play_game(agent0, agent1, deck: list[int]) -> int:
    """Play one game. Returns the winner: 0 or 1 (player index), or 2 for a draw."""
    obs, start_data = battle_start(deck, deck)
    if obs is None:
        raise ValueError(f"battle_start failed: player {start_data.errorPlayer}, "
                         f"error {start_data.errorType}")
    agents = [agent0, agent1]
    try:
        for _ in range(MAX_DECISIONS):
            result = obs["current"]["result"]
            if result != -1:  # -1 means the game is still going
                return result
            player = obs["current"]["yourIndex"]  # who decides now
            choice = agents[player](obs)
            obs = battle_select(choice)
        raise RuntimeError(f"game exceeded {MAX_DECISIONS} decisions")
    finally:
        battle_finish()  # always free the game, even after a crash


def evaluate(tested, opponent, n_games: int, deck: list[int]) -> dict:
    """Play n_games, alternating seats. Counts are from the tested agent's view."""
    stats = {"wins": 0, "losses": 0, "draws": 0, "errors": 0}
    for g in range(n_games):
        my_seat = g % 2  # even game: seat 0, odd game: seat 1
        players = (tested, opponent) if my_seat == 0 else (opponent, tested)
        try:
            winner = play_game(players[0], players[1], deck)
        except Exception as exc:
            stats["errors"] += 1
            if stats["errors"] == 1:  # show the first crash, count the rest
                print(f"  game {g} crashed: {type(exc).__name__}: {exc}")
            continue
        if winner == 2:
            stats["draws"] += 1
        elif winner == my_seat:
            stats["wins"] += 1
        else:
            stats["losses"] += 1
        if (g + 1) % 100 == 0:
            print(f"  {g + 1}/{n_games} games, {stats['wins']} wins")
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("games", type=int, nargs="?", default=1000)
    parser.add_argument("--baseline", action="store_true",
                        help="test random vs random instead of agent/main.py")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    # Fixes the agents' random choices only. The simulator has its own RNG
    # (coin flips, shuffles), so results still vary run to run.
    random.seed(args.seed)
    tested = random_agent.agent if args.baseline else my_agent.agent
    name = "random (baseline)" if args.baseline else "agent/main.py"

    print(f"Testing {name} vs random, {args.games} games, seed {args.seed}")
    start = time.time()
    s = evaluate(tested, random_agent.agent, args.games, load_deck())
    elapsed = time.time() - start

    print(f"\nGames: {args.games}  Wins: {s['wins']}  Losses: {s['losses']}  "
          f"Draws: {s['draws']}  Errors: {s['errors']}")
    print(f"Win rate: {100 * s['wins'] / args.games:.1f}%  ({elapsed:.1f}s)")


if __name__ == "__main__":
    main()
