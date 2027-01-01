# ptcg-agent

AI agent for
the [Pokémon TCG AI Battle Challenge Playground](https://www.kaggle.com/competitions/the-pokemon-company-ptcg-ai-battle-challenge-playground)
on Kaggle.

Each turn the agent receives an observation (`logs`, `current`, `select`) and returns the indices of the options it
picks. Simulator docs: https://matsuoinstitute.github.io/cabt/

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Kaggle CLI: create an API token in Kaggle settings and save it to `~/.kaggle/kaggle.json`. Join the competition and
accept the rules first.

```bash
kaggle competitions download -c the-pokemon-company-ptcg-ai-battle-challenge-playground -p data/
```

The simulator (`agent/cg/`) is not in this repo: its license doesn't allow posting it publicly. After downloading and
unzipping the competition data, copy it from the sample submission:

```bash
cp -r data/sample_submission/sample_submission/sample_submission/cg agent/cg
```

## Build and submit

```bash
bash build.sh   # creates submission.tar.gz from agent/
```

Upload `submission.tar.gz` on the competition's Submit page. Limit is 5 submissions a day, and only the latest 2 count.

## Evaluate locally

```bash
python train/evaluate.py              # 1,000 games vs the random agent (~10 s)
python train/evaluate.py 20           # quick check
python train/evaluate.py --baseline   # random vs random, should be ~50%
```

The tested agent (`agent/main.py`) and the frozen random agent (`train/random_agent.py`) swap seats every game. The
simulator has its own randomness, so results vary by about ±2.5 points at 1,000 games.

## Watch a replay

A terminal viewer for Kaggle match replays, built with [Rich](https://github.com/Textualize/rich).

```bash
pip install rich
python viewer/watch.py
```

Download a replay from Kaggle, put it in `replays/`, and set `REPLAY_PATH` and `MY_NAME` in `viewer/watch.py`.

## Status

Full log of every tested change and Kaggle rating: [RESULTS.md](RESULTS.md).

| Version | Change                                                                             | Win rate vs random (1,000 games)                         |
|---------|------------------------------------------------------------------------------------|----------------------------------------------------------|
| v0      | Kaggle's sample random agent                                                       | 49.8%                                                    |
| v1      | Main-turn move priority: Evolve > Attach > Play > Ability > Attack > End > Retreat | 77.3%                                                    |
| v2      | When attacking, use the last attack listed                                         | 91.0%                                                    |
| v3      | Use Hammer-lanche when available, otherwise the last attack listed                 | 90.7% (and 55.4% vs v2 over 4,000 games)                 |
| v4      | Always choose to go first                                                          | 93.0% (and 58.9% vs v3 over 4,000 games)                 |
| v5      | Deck: 4 Water Energy replaced with 4 Poké Pad                                      | 95.4% (and 53.3% vs v4 over 4,000 games)                 |
| v6      | Only use Hammer-lanche with more than 6 cards left in the deck                     | 95.8% (and 50.0% vs v5 over 6,000 games)                 |
| v7      | Send Energy to the bench once the active Pokémon has 3                             | 95.5% (and 50.8% vs v6 over 6,000 games)                 |
| v8      | Beat Crustle with Kyogre, since Mega Abomasnow can't damage it                     | 95.4% (and 58.8% vs a Crustle deck, up from 40.8%)       |
| v9      | After a knockout, bring in the Pokémon with the most Energy                        | 95.2% (and 52.2% vs v8 over 5,000 games)                 |
| v10     | New deck: Teal Mask Ogerpon ex                                                     | 99.1% (and 72.3% vs v9 over 2,000 games)                 |
| v11     | Stop using Abilities with 20 or fewer cards left                                   | 99.0% (and 25.7% vs a real Crustle deck, up from 8.9%)   |
| v12     | Keep Energy on Ogerpon when it's active                                            | 99.6% (and 52.3% vs v11 over 5,000 games)                |
| v13     | New deck: Mega Froslass ex                                                         | 98.9% (and 63.9% vs v12 over 2,000 games)                |
| v14     | Use Resentful Refrain when the opponent holds more than 3 cards                    | 98.6% (and 53.1% vs v13 over 3,000 games)                |
| v15     | Play Wally's Compassion before attaching Energy, only when hurt                    | 99.0% (and 60.5% vs v14 over 4,000 games)                |
| v16     | Never use a Stadium's Ability                                                      | 99.3% (and 78.4% vs a Surfing Beach deck, up from 57.7%) |
| v17     | Save Boss's Orders for when Crustle is in front                                    | 99.5% (Crustle decks: 51.6% average, up from 46.0%)      |
| v18     | Only use Boss's Orders to get a better knockout                                    | 98.6% (and 50.4% vs v17 over 4,000 games)                |
| v19     | Add Mega Starmie ex to beat Crustle                                                | 99.4% (Crustle decks: 76.8% average, up from 43.5%)      |
| v20     | Retreat a stuck Snorunt or Staryu into Mega Froslass ex                            | 98.9% (and 51.8% vs v19 over 3,600 games)                |
| v21     | Add Xerosic's Machinations to beat Alakazam                                        | 99.4% (Alakazam decks: 87.4% average, up from 67.1%)     |

- [x] Baseline: Kaggle's sample random agent with the sample Mega Abomasnow ex Water deck
- [x] Rules-based main-turn move priorities
- [x] Local win-rate evaluation script (`train/evaluate.py`)
- [x] Attack choice
- [ ] More rules: Energy targets, deck searches

## Structure

```
agent/       submission files (main.py, deck.csv; cg/ simulator is gitignored)
train/       local evaluation: evaluate.py, random_agent.py (not submitted)
data/        competition data (gitignored)
build.sh     builds submission.tar.gz
RESULTS.md   results log for every tested change
```
