# Results

Setup for every local test: 1,000 games against the random agent, swapping who is player 0 each game. Any change to this
setup is noted in the row.

| Date         | Version | Change                                                                                                                                 | Opponent | Games | Win rate | Kept? | Kaggle rating                                                                                                                              | Commit  |
|--------------|---------|----------------------------------------------------------------------------------------------------------------------------------------|----------|-------|----------|-------|--------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Dec 22, 2026 | v0      | Kaggle's sample random agent                                                                                                           | itself   | 1,000 | 49.8%    | Yes   | 600 (starting); 373.5 on Dec 23, 2026, 12:27 AM ET (still settling); 139.4 on Dec 23, 2026, 1:20 AM ET; -44.2 on Dec 23, 2026, 10:03 AM ET | ce1837c |
| Dec 23, 2026 | v1      | Main turn: take the first available move in the order Evolve > Attach > Play > Ability > Attack > End > Retreat (other choices random) | random   | 1,000 | 77.3%    | Yes   | TBD                                                                                                                                        | f58f465 |

## Surprises

- The v0 random agent's Kaggle rating went negative (600 → -44.2 within about 10 hours). The rating has no floor at 0,
  so it kept falling while v0 lost.
- `random.seed` doesn't make test runs repeatable: the simulator has its own randomness, so the same 200-game test gave
  76%, 78% and 81%. Treat differences under ~3 points at 1,000 games as noise.

## What I learned

_One sentence per session, in my words._

## Credits

- **Kaggle provided:** the simulator (`agent/cg/`), the starter random agent (originally `agent/main.py`), and the
  sample Mega Abomasnow ex Water deck (`agent/deck.csv`).

## Screenshots

_None saved yet._
