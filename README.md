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
 
## Structure
 
```
agent/    submission files (main.py, deck.csv)
train/    training and self-play code (not submitted)
data/     competition data (gitignored)
build.sh  builds submission.tar.gz
```
