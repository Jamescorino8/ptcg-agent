# Results

Setup for every local test: 1,000 games against the random agent, swapping who is player 0 each game. Any change to this
setup is noted in the row.

| Date         | Version | Change                                                                                                                                 | Opponent | Games | Win rate | Kept? | Kaggle rating                                                                                                                              | Commit  |
|--------------|---------|----------------------------------------------------------------------------------------------------------------------------------------|----------|-------|----------|-------|--------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Dec 22, 2026 | v0      | Kaggle's sample random agent                                                                                                           | itself   | 1,000 | 49.8%    | Yes   | 600 (starting); 373.5 on Dec 23, 2026, 12:27 AM ET (still settling); 139.4 on Dec 23, 2026, 1:20 AM ET; -44.2 on Dec 23, 2026, 10:03 AM ET | ce1837c |
| Dec 23, 2026 | v1      | Main turn: take the first available move in the order Evolve > Attach > Play > Ability > Attack > End > Retreat (other choices random) | random   | 1,000 | 77.3%    | Yes   | 302.3 on Dec 23, 2026, 11:35 AM ET (still settling) | f58f465 |
| Dec 23, 2026 | v2      | When attacking, take the last attack listed instead of the first (move order same as v1) | random   | 1,000 | 91.0%    | Yes   | TBD | a31a640 |
| Dec 23, 2026 | v3      | When attacking, use Hammer-lanche if available, otherwise the last attack listed (same as v2). Setup change: also tested against v2, because random is too weak to show the difference | random; v2 | 1,000; 4,000 | 90.7%; 55.4% | Yes   | TBD | TBD |

## Surprises

- The v0 random agent's Kaggle rating went negative (600 → -44.2 within about 10 hours). The rating has no floor at 0,
  so it kept falling while v0 lost.
- `random.seed` doesn't make test runs repeatable: the simulator has its own randomness, so the same 200-game test gave
  76%, 78% and 81%. Treat differences under ~3 points at 1,000 games as noise.
- While writing v2, comparing a position to a move type (`matches[0] == OptionType.ATTACK`) didn't crash. The agent just
  kept playing like v1 (about 78%), and only the 1,000-game test showed it.
- v3 had another silent bug: comparing attack IDs with `is` instead of `==` made it play exactly like v2 (50.4% over
  4,000 games against v2). With `==` it won 55.4%.
- v3 scores about the same as v2 against random (90.7% vs 91.0%) but beats v2 head to head. A weak opponent can hide an
  improvement.

## What I learned

**v1 to v2 (Dec 23, 2026)**

- **What we noticed:** I printed the choices my agent gets each turn. When it had two attacks, v1 always took the first
  one, which was often the weaker one.
- **What we tried:** Claude tested a few ideas. Changing which Pokémon gets Energy barely helped, but taking the last
  attack listed helped a lot, so that became v2.
- **What went wrong:** My first version crashed. After I fixed that, it ran without errors but still won only about 78%,
  the same as v1. I was comparing an attack's position in the list to a move type, so the new rule almost never ran.
- **What fixed it:** I checked the type of move the loop was looking for instead. The win rate against random went from
  77.3% to 91.0%.
- **What I learned:** Code that runs isn't always code that works. Testing over 1,000 games showed me the bug when there
  was no error message.

## Credits

- **Kaggle provided:** the simulator (`agent/cg/`), the starter random agent (originally `agent/main.py`), and the
  sample Mega Abomasnow ex Water deck (`agent/deck.csv`).
- **I wrote:** the first README, the start of v1 (the `MOVE_PRIORITY` list and the main-turn check), and the v2 and v3 attack
  code.
- **AI (Claude) helped with:** `build.sh`, the rest of the v1 loop, the evaluation scripts (`train/evaluate.py`,
  `train/random_agent.py`), the v1 to v3 strategy ideas, code outlines, hints and debugging for v2 and v3, the v3 vs v2
  test, code review, code comments, README updates, and this file.

## Screenshots

_None saved yet._
