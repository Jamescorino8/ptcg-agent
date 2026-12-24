# Results

Setup for every local test: 1,000 games against the random agent, swapping who is player 0 each game. Any change to this
setup is noted in the row.

| Date         | Version | Change                                                                                                                                 | Opponent | Games | Win rate | Kept? | Kaggle rating                                                                                                                              | Commit  |
|--------------|---------|----------------------------------------------------------------------------------------------------------------------------------------|----------|-------|----------|-------|--------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Dec 22, 2026 | v0      | Kaggle's sample random agent                                                                                                           | itself   | 1,000 | 49.8%    | Yes   | 600 (starting); 373.5 on Dec 23, 2026, 12:27 AM ET (still settling); 139.4 on Dec 23, 2026, 1:20 AM ET; -44.2 on Dec 23, 2026, 10:03 AM ET; -52.4 on Dec 23, 2026, 12:05 PM ET | ce1837c |
| Dec 23, 2026 | v1      | Main turn: take the first available move in the order Evolve > Attach > Play > Ability > Attack > End > Retreat (other choices random) | random   | 1,000 | 77.3%    | Yes   | 302.3 on Dec 23, 2026, 11:35 AM ET (still settling); 251.4 on Dec 23, 2026, 12:05 PM ET | f58f465 |
| Dec 23, 2026 | v2      | When attacking, take the last attack listed instead of the first (move order same as v1) | random   | 1,000 | 91.0%    | Yes   | 277.8 on Dec 23, 2026, 12:05 PM ET (28 min after upload, still settling); 252.5 on Dec 23, 2026, 12:27 PM ET; 213.7 on Dec 23, 2026, 7:11 PM ET (no longer active) | a31a640 |
| Dec 23, 2026 | v3      | When attacking, use Hammer-lanche if available, otherwise the last attack listed (same as v2). Setup change: also tested against v2, because random is too weak to show the difference | random; v2 | 1,000; 4,000 | 90.7%; 55.4% | Yes   | 600 (starting) on Dec 23, 2026, 12:05 PM ET; 252.1 on Dec 23, 2026, 12:27 PM ET (31 min after upload, still settling); 202.2 on Dec 23, 2026, 7:11 PM ET (7h after upload) | 4d827a3 |
| Dec 23, 2026 | v4      | Always choose to go first (v3 answered at random). Setup change: also tested against v3 | random; v3 | 1,000; 4,000 | 93.0%; 58.9% | Yes   | 360.8 on Dec 23, 2026, 7:11 PM ET (3h after upload, still settling); 328 on Dec 23, 2026, 10:59 PM ET | 323d213 |
| Dec 23, 2026 | v5      | Deck change, no code change: 4 Water Energy replaced with 4 Poké Pad, which can find Snover or Kyogre. Setup change: opponents used the v4 deck; also tested against v4 | random; v4 | 1,000; 4,000 | 95.4%; 53.3% | Yes   | TBD | TBD |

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
- v4 had a third silent bug: comparing the whole option to `OptionType.YES` instead of `option.type`. The agent still
  answered at random and tied v3 (50.3% over 4,000 games). Fixed, it won 58.9%.
- Going first matters a lot with this deck: in a 3,000-game test against v3, always going second won only 39.7%.
- I looked at the end of six v4 losses on Kaggle. In five, I ran out of Pokémon. In the sixth, I had 1 Prize card left to
  take but my deck was empty, probably because Hammer-lanche discards 6 cards each time.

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
- **I wrote:** the first README, the start of v1 (the `MOVE_PRIORITY` list and the main-turn check), the v2 and v3 attack
  code, the v4 go-first rule, and
  the v5 deck edit. I also reviewed the Kaggle losses that led to v5.
- **AI (Claude) helped with:** `build.sh`, the rest of the v1 loop, the evaluation scripts (`train/evaluate.py`,
  `train/random_agent.py`), the v1 to v5 strategy ideas, code outlines, hints and debugging for v2 to v4, the version vs
  version tests, code review, code comments, README updates, and this file.

## Screenshots

- Dec 23, 2026, 12:05 PM ET: Kaggle submissions page with v0 to v3 ratings (`Screenshot_2026-12-23_at_12.05.08PM.png`)
- Dec 23, 2026, 12:27 PM ET: same page, v3's first rating after 600 (`Screenshot_2026-12-23_at_12.27.15PM.png`)
- Dec 23, 2026, 7:11 PM ET: v0 to v4 ratings, v4 highest at 360.8 (`Screenshot_2026-12-23_at_7.11.42PM.png`)
- Dec 23, 2026, 10:59 PM ET: v4 loss to Duo Trio, no Pokémon left with 3 Mega Abomasnow ex in hand (`Screenshot_2026-12-23_at_10.59.26PM.png`)
- Dec 23, 2026, 11:00 to 11:01 PM ET: five more v4 losses: sarasibo, Wanchen Xu, 7N's Solo, Constantine Chenn, Pookimoonn
  (`Screenshot_2026-12-23_at_11.00.39PM.png`, `11.01.03PM`, `11.01.15PM`, `11.01.22PM`, `11.01.29PM`)
