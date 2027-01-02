# Pokémon TCG Agent

A rules-based Python bot that plays the Pokémon Trading Card Game, built for Kaggle's
[Pokémon TCG AI Battle Challenge Playground](https://www.kaggle.com/competitions/the-pokemon-company-ptcg-ai-battle-challenge-playground).
It's my first Kaggle competition.

There's no machine learning here. The agent reads the game state, looks at its legal moves, and picks one using rules I've
improved over 21 versions.

<!-- Demo GIF goes here -->

## Results so far

|                               |                                                     |
|-------------------------------|-----------------------------------------------------|
| Kaggle rating                 | 209.6 (v3) to 515.9 (v18, highest after a full day) |
| Versions                      | 21, each tested in local games before I kept it     |
| Win rate against random moves | 99.4% over 1,000 games (v21)                        |

Every change, test and rating is in [RESULTS.md](RESULTS.md), including the ideas that didn't work.

## How it works

Each turn, the agent goes through its moves in a fixed order: evolve, attach Energy, play cards, use Abilities, attack.
On top of that are rules for specific situations, such as:

- **Boss's Orders:** only switch the opponent's Pokémon if it leads to a better knockout
- **Crustle:** it blocks damage from my main attacker, so power up Mega Starmie ex, which ignores that
- **Alakazam:** it hits harder with more cards in hand, so make the opponent discard
- **Healing:** heal before attaching Energy, because healing returns it to my hand

## Play against it

`viewer/play.py` lets you play a full game against the agent in the terminal. You pick moves by number, and a log shows what
the agent did on its turn.

## Replay viewer

`viewer/watch.py` plays Kaggle match replays in the terminal, with the board, a log of each turn, and the choices each
player had. I built it with [Rich](https://github.com/Textualize/rich) to see what my agent was doing wrong.

## What I've learned

- **Watching losses beat reading win rates.** In ten real matches, 7 of 24 Boss's Orders plays gave up a better knockout.
  Fixing it made no real difference in local tests, but that version has my highest full-day rating.
- **A test is only as good as the opponent.** My local tests said I beat Alakazam about 95% of the time. Real opponents
  beat me with it five times in a row, because my practice bot was playing it badly.
- **Most ideas don't work.** Testing them first saved me from keeping changes that only sounded good.

## In progress

- [ ] Final submission (January 8, 2027)
- [ ] Setup and run instructions
- [ ] `play.py`: show which Pokémon each Energy or evolution is for

The simulator isn't in this repo because its license doesn't allow sharing it publicly. It comes with the competition
data on Kaggle, and everything here needs it to run.

## Project structure

```
agent/       the agent and its deck
train/       local testing against a random agent
viewer/      replay viewer and playable game
build.sh     packages the agent for Kaggle
RESULTS.md   log of every tested change
```

## Credits

- **Kaggle** provided the simulator, the starter random agent and the first sample deck.
- **wdz1314520** on Kaggle built the Mega Froslass ex deck that my current deck is based on.
- **Claude** helped with strategy ideas, replay analysis, test scripts, debugging, code review and the viewer's styling.

This is a personal project and isn't affiliated with The Pokémon Company.
