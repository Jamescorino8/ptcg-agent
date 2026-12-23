# ptcg-agent
 
AI agent for the [Pokémon TCG AI Battle Challenge Playground](https://www.kaggle.com/competitions/the-pokemon-company-ptcg-ai-battle-challenge-playground) on Kaggle.
 
Each turn the agent receives an observation (`logs`, `current`, `select`) and returns the indices of the options it picks. Simulator docs: https://matsuoinstitute.github.io/cabt/
 
## Setup
 
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
 
Kaggle CLI: create an API token in Kaggle settings and save it to `~/.kaggle/kaggle.json`. Join the competition and accept the rules first.
 
```bash
kaggle competitions download -c the-pokemon-company-ptcg-ai-battle-challenge-playground -p data/
```

The simulator (`agent/cg/`) is not in this repo: its license doesn't allow posting it publicly. After downloading and unzipping the competition data, copy it from the sample submission:

```bash
cp -r data/sample_submission/sample_submission/sample_submission/cg agent/cg
```

## Build and submit

```bash
bash build.sh   # creates submission.tar.gz from agent/
```

Upload `submission.tar.gz` on the competition's Submit page. Limit is 5 submissions a day, and only the latest 2 count.

## Status

- [x] Baseline: Kaggle's sample random agent with the sample Mega Abomasnow ex Water deck (leaderboard score ~600)
- [ ] Rules-based MAIN-phase priorities
- [ ] Local win-rate evaluation script (`train/`)
- [ ] More rules: Energy targets, attack choice, deck searches

## Structure
 
```
agent/    submission files (main.py, deck.csv)
train/    training and self-play code (not submitted)
data/     competition data (gitignored)
build.sh  builds submission.tar.gz
```
