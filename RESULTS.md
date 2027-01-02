# Results

Setup for every local test: 1,000 games against the random agent, swapping who is player 0 each game. Any change to this
setup is noted in the row.

| Date         | Version | Change                                                                                                                                                                                                                                                                                                       | Opponent                                                                                                              | Games                             | Win rate                                                                                                                                             | Kept?                                          | Kaggle rating                                                                                                                                                                                                                     | Commit  |
|--------------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Dec 22, 2026 | v0      | Kaggle's sample random agent                                                                                                                                                                                                                                                                                 | itself                                                                                                                | 1,000                             | 49.8%                                                                                                                                                | Yes                                            | 600 (starting); 373.5 on Dec 23, 2026, 12:27 AM ET (still settling); 139.4 on Dec 23, 2026, 1:20 AM ET; -44.2 on Dec 23, 2026, 10:03 AM ET; -52.4 on Dec 23, 2026, 12:05 PM ET                                                    | ce1837c |
| Dec 23, 2026 | v1      | Main turn: take the first available move in the order Evolve > Attach > Play > Ability > Attack > End > Retreat (other choices random)                                                                                                                                                                       | random                                                                                                                | 1,000                             | 77.3%                                                                                                                                                | Yes                                            | 302.3 on Dec 23, 2026, 11:35 AM ET (still settling); 251.4 on Dec 23, 2026, 12:05 PM ET                                                                                                                                           | f58f465 |
| Dec 23, 2026 | v2      | When attacking, take the last attack listed instead of the first (move order same as v1)                                                                                                                                                                                                                     | random                                                                                                                | 1,000                             | 91.0%                                                                                                                                                | Yes                                            | 277.8 on Dec 23, 2026, 12:05 PM ET (28 min after upload, still settling); 252.5 on Dec 23, 2026, 12:27 PM ET; 213.7 on Dec 23, 2026, 7:11 PM ET (no longer active)                                                                | a31a640 |
| Dec 23, 2026 | v3      | When attacking, use Hammer-lanche if available, otherwise the last attack listed (same as v2). Setup change: also tested against v2, because random is too weak to show the difference                                                                                                                       | random; v2                                                                                                            | 1,000; 4,000                      | 90.7%; 55.4%                                                                                                                                         | Yes                                            | 600 (starting) on Dec 23, 2026, 12:05 PM ET; 252.1 on Dec 23, 2026, 12:27 PM ET (31 min after upload, still settling); 202.2 on Dec 23, 2026, 7:11 PM ET (7h after upload); 209.6 on Dec 24, 2026, 10:16 AM ET (no longer active) | 4d827a3 |
| Dec 23, 2026 | v4      | Always choose to go first (v3 answered at random). Setup change: also tested against v3                                                                                                                                                                                                                      | random; v3                                                                                                            | 1,000; 4,000                      | 93.0%; 58.9%                                                                                                                                         | Yes                                            | 360.8 on Dec 23, 2026, 7:11 PM ET (3h after upload, still settling); 328 on Dec 23, 2026, 10:59 PM ET; 296.4 on Dec 24, 2026, 10:16 AM ET (18h after upload); 291.5 on Dec 24, 2026, 3:43 PM ET (no longer active)                | 323d213 |
| Dec 23, 2026 | v5      | Deck change, no code change: 4 Water Energy replaced with 4 Poké Pad, which can find Snover or Kyogre. Setup change: opponents used the v4 deck; also tested against v4                                                                                                                                      | random; v4                                                                                                            | 1,000; 4,000                      | 95.4%; 53.3%                                                                                                                                         | Yes                                            | 373.7 on Dec 24, 2026, 10:16 AM ET (11h after upload); 387.2 on Dec 24, 2026, 3:43 PM ET (no longer active)                                                                                                                       | 0ac3675 |
| Dec 24, 2026 | v6      | Only use Hammer-lanche with more than 6 cards left in my deck, otherwise the last attack listed. Setup change: also tested against v5                                                                                                                                                                        | random; v5                                                                                                            | 1,000; 6,000                      | 95.8%; 50.0%                                                                                                                                         | Yes (tie, but fixes a real Kaggle loss)        | 457 on Dec 24, 2026, 10:52 AM ET (first half hour, still settling); 281.0 on Dec 24, 2026, 3:43 PM ET (5h after upload); 345.3 on Dec 25, 2026, 11:36 AM ET (1 day after upload)                                                  | 0283216 |
| Dec 24, 2026 | v7      | If the active Pokémon has 3 or more Energy, attach to the bench instead. Setup change: also tested against v6, and against three practice decks (Crustle, Mega Excadrill ex, Mega Starmie ex) played by v6                                                                                                   | random; v6; Crustle; Excadrill; Starmie                                                                               | 1,000; 6,000; 2,000 each          | 95.5%; 50.8%; 41.2%; 57.1%; 67.2% (v6 got 41.9%, 56.3%, 66.2% on the practice decks)                                                                 | Yes (about even, small gain at best)           | Not uploaded                                                                                                                                                                                                                      | 49e1d5b |
| Dec 24, 2026 | v8      | Against Crustle: send Energy to benched Kyogre, choose Kyogre after a knockout, and don't attack with Mega Abomasnow ex. Setup change: also tested against v7 and the practice decks (played by v6)                                                                                                          | random; v7; Crustle; Excadrill; Starmie                                                                               | 1,000; 3,000; 2,500; 1,200; 1,200 | 95.4%; 51.3%; 58.8%; 56.1%; 65.8% (v7 got 40.8% vs Crustle)                                                                                          | Yes                                            | 380.2 on Dec 24, 2026, 3:43 PM ET (4h after upload, still settling); 341.7 on Dec 25, 2026, 11:36 AM ET (1 day after upload); 330.0 on Dec 25, 2026, 9:37 PM ET                                                                   | a3ae18a |
| Dec 24, 2026 | v9      | After a knockout, bring in the benched Pokémon with the most Energy (counted up to 3), with HP as the tiebreaker. The Crustle rule still goes first. Setup change: also tested against v8 and new practice decks based on my Kaggle opponents (Metal and Mega Lucario ex played by v8, Crustle played by v6) | random; v8; Metal; Lucario; Crustle                                                                                   | 1,000; 5,000; 4,500; 4,500; 2,500 | 95.2%; 52.2%; 44.3%; 70.6%; 60.3% (v8 got 41.5% vs Metal, 67.3% vs Lucario, 58.8% vs Crustle)                                                        | Yes                                            | 292.2 on Dec 25, 2026, 9:37 PM ET (10h after upload); 358.1 on Dec 26, 2026, 12:20 PM ET (1 day after upload); 323.3 on Dec 26, 2026, 8:39 PM ET                                                                                  | 9dcfe79 |
| Dec 25, 2026 | v10     | New deck, no code change: Teal Mask Ogerpon ex (Grass) replaces the sample Mega Abomasnow ex deck. Setup change: opponents used the v9 deck (random and v9) or the practice decks, all but random played by v9                                                                                               | random; v9; Metal; Lucario; Starmie; Crustle                                                                          | 1,000; 2,000; 1,000 each          | 99.1%; 72.3%; 90.3%; 90.3%; 96.3%; 48.6% (v9's deck got 40.7% vs Metal, 62.0% vs Lucario, 63.7% vs Starmie, 50.7% vs Crustle, over 300 games each)   | Yes                                            | 412.6 on Dec 26, 2026, 12:20 PM ET (15h after upload); 445.8 on Dec 26, 2026, 8:39 PM ET (1 day after upload); 408.3 on Dec 27, 2026, 9:41 PM ET (2 days after upload); 433.5 on Dec 28, 2026, 1:11 PM ET (no longer active)      | 9a98148 |
| Dec 26, 2026 | v11     | Don't use Abilities with 20 or fewer cards left in my deck, since Ogerpon's Ability draws a card. Setup change: also tested against v10 and four real decks from my Kaggle replays, played by v10                                                                                                            | random; v10; Lucario; Ogerpon/Hydrapple; Crustle; Alakazam                                                            | 1,000; 3,000; 1,000 each          | 99.0%; 49.4%; 94.4%; 90.2%; 25.7%; 93.4% (v10 got 89.3%, 89.9%, 8.9%, 88.5% against the four real decks)                                             | Yes                                            | 600 (starting) on Dec 26, 2026, 8:39 PM ET; 423.1 on Dec 27, 2026, 9:41 PM ET (1 day after upload); 407.5 on Dec 28, 2026, 1:11 PM ET (2 days after upload)                                                                       | 23eeee2 |
| Dec 26, 2026 | v12     | Don't send Energy to the bench when Ogerpon is active, since its attack does 30 more damage per Energy. Setup change: also tested against v11 and the four real decks, now played by v11                                                                                                                     | random; v11; Lucario; Ogerpon/Hydrapple; Crustle; Alakazam                                                            | 1,000; 5,000; 1,000 each          | 99.6%; 52.3%; 91.9%; 93.3%; 21.1%; 97.1% (v11 got 90.8%, 92.7%, 22.1%, 98.2% against the four real decks)                                            | Yes (small gain vs v11, tie vs the real decks) | Not uploaded                                                                                                                                                                                                                      | 113d382 |
| Dec 28, 2026 | v13     | New deck, no code change: wdz1314520's Mega Froslass ex deck, copied from a replay of a match I lost. Setup change: opponents used the v12 deck (random and v12) or seven real decks from my Kaggle replays, all but random played by v12                                                                    | random; v12; Lucario; Crustle (OneOne213); Crustle (Devyanshi_Parihar); Alakazam; Snover; Dragapult; Ogerpon mix      | 1,000; 2,000; 500 each            | 98.9%; 63.9%; 75.4%; 60.2%; 53.6%; 93.8%; 64.6%; 96.8%; 89.8% (v12 got 94.4%, 21.6%, 41.0%, 98.2%, 74.8%, 99.6%, 98.4% against the seven real decks) | Yes                                            | 501.3 on Dec 28, 2026, 1:11 PM ET (33 min after upload, still settling); 381.9 on Dec 29, 2026, 11:07 AM ET (about 22h after upload); stopped at 373.8 when v17 replaced it                                                       | 2f516ce |
| Dec 28, 2026 | v14     | With Mega Froslass ex, use Resentful Refrain when the opponent holds more than 3 cards, otherwise Absolute Snow. Setup change: also tested against v13 and the seven real decks, played by v12                                                                                                               | random; v13; Lucario; Crustle (OneOne213); Crustle (Devyanshi_Parihar); Alakazam; Snover; Dragapult; Ogerpon mix      | 1,000; 3,000; 500 each            | 98.6%; 53.1%; 75.6%; 57.4%; 59.2%; 93.4%; 61.4%; 95.8%; 92.2% (average 76.4%, v13 got 75.3%)                                                         | Yes                                            | TBD                                                                                                                                                                                                                               | 6dc8d45 |
| Dec 28, 2026 | v15     | Only play Wally's Compassion before attaching Energy, and only when the active Mega Froslass ex has taken 100 or more damage. Setup change: also tested against v12, v14 and the seven real decks, played by v12                                                                                             | random; v12; v14; Lucario; Crustle (OneOne213); Crustle (Devyanshi_Parihar); Alakazam; Snover; Dragapult; Ogerpon mix | 1,000; 2,000; 4,000; 450 each     | 99.0%; 75.2%; 60.5%; 83.8%; 61.6%; 61.1%; 96.2%; 72.9%; 98.0%; 91.1% (average 80.7%, v14 got 78.0%)                                                  | Yes                                            | 459.5 on Dec 29, 2026, 11:07 AM ET (about 22h after upload); 452.6 on Dec 30, 2026, 10:04 AM ET; 444.3 on Dec 30, 2026, 12:24 PM ET, as v18 replaced it                                                                           | cc6b025 |
| Dec 29, 2026 | v16     | Never use a Stadium's Ability, such as the opponent's Surfing Beach. Setup change: also tested against v15 and the five new decks from the v15 replays, played by v15                                                                                                                                        | random; v15; Hangrui Jiao; realcdh; karthic Chockalingam S; boonies; Jules Evers (Crustle)                            | 1,000; 1,800; 900 each            | 99.3%; 49.3%; 78.4%; 75.0%; 90.8%; 90.7%; 10.0% (average 69.0%, v15 got 66.1%)                                                                       | Yes                                            | not uploaded separately (included in v17)                                                                                                                                                                                         | 25bb373 |
| Dec 29, 2026 | v17     | Against Crustle decks, save Boss's Orders until Crustle is active, then pull in the opponent's lowest-HP benched Pokémon that isn't a Crustle. Setup change: also tested against v16, three Crustle decks and ten other real decks, all played by v15                                                        | random; v16; Crustle (OneOne213); Crustle (Devyanshi_Parihar); Crustle (Jules Evers); ten other decks                 | 1,000; 2,000; 800 each; 340 each  | 99.5%; 49.3%; 67.8%; 77.7%; 9.4% (Crustle average 51.6%, v16 got 46.0%); other decks average 82.6% (v16 got 83.2%)                                   | Yes                                            | 600.0 (starting) on Dec 29, 2026, 12:08 PM ET, 2 minutes after upload; 486.1 on Dec 30, 2026, 10:04 AM ET (about 22h after upload); 484.9 on Dec 30, 2026, 12:24 PM ET; 464.5 on Dec 31, 2026, 12:14 PM ET; stopped at 466.1 when v19 replaced it | 39857bd |
| Dec 30, 2026 | v18     | Only play Boss's Orders if it gets a more valuable knockout than the opponent's active Pokémon, and pull in the most valuable target. Setup change: also tested against v17, the 14 earlier real decks and five new ones from the v17 replays, all played by v17                                             | random; v17; 14 earlier real decks; five new real decks                                                               | 1,000; 4,000; 200 each; 500 each  | 98.6%; 50.4%; average 75.1% (v17 got 75.8%); average 77.4% (v17 got 74.6% over 250 each)                                                                | Yes, because the replays showed the mistake, not because of the local results | 515.9 on Dec 31, 2026, 12:14 PM ET (about 24h after upload); 491.4 on Jan 1, 2027, 12:38 PM ET; stopped at 500.8 when v20 replaced it                                                                                             | 605871b |
| Dec 31, 2026 | v19     | Deck and rules for Crustle: 1 Water Energy and 1 Night Stretcher replaced with 1 Staryu and 1 Mega Starmie ex, whose attack ignores Crustle's protection. Against Crustle decks, power it up, switch to it, and search for it. Setup change: opponents used real decks, all played by v17, except v18, which used its own deck | random; v18; four Crustle decks; 15 other real decks                                                                  | 1,000; 4,000; 800 each; 350 each  | 99.4%; 47.5%; average 76.8% (v18 got 43.5% over 250 each); average 83.9% (v18 got 84.1% over 220 each)                                                  | Yes, for the Crustle gain                                                     | 506.3 on Jan 1, 2027, 12:38 PM ET (about a day after upload); stopped at 505.7 when v21 replaced it                                                                                                                               | e950633 |
| Jan 1, 2027  | v20     | If Snorunt or Staryu is stuck as the active Pokémon, put Energy on a benched Mega Froslass ex and retreat into it. Setup change: also tested against v19, real decks played by v17, and only the games where Staryu starts as the active Pokémon                                                                               | random; v19; four Crustle decks; 15 other real decks; games that start with Staryu                                    | 1,000; 3,600; 300 each; 150 each; 4,309 | 98.9%; 51.8%; average 77.2% (v19 got 76.1%); average 83.2% (v19 got 83.5%); 81.2% (v19 got 79.8%)                                                       | Yes, mostly because a replay showed the mistake                               | 516.0 on Jan 2, 2027, 3:30 PM ET (about a day after upload)                                                                                                                                                                       | 67dc67b |
| Jan 1, 2027  | v21     | Deck and rule for Alakazam: 3 Boss's Orders replaced with 3 Xerosic's Machinations, played only against Alakazam decks when the opponent holds 10 or more cards. Setup change: Alakazam decks were played by a new practice opponent that saves its cards; the other real decks were played by v17                             | random; v20; four Alakazam decks; 12 other real decks; four Crustle decks                                             | 1,000; 4,000; 250 each; 150 each; 200 each | 99.4%; 52.0%; average 87.4% (v20 got 67.1%); average 80.5% (v20 got 81.8%); average 75.4% (v20 got 76.5%)                                               | Yes                                                                           | 511.0 on Jan 2, 2027, 3:30 PM ET (about 23h after upload)                                                                                                                                                                         | 205cbd8 |
| Jan 2, 2027  | v22     | Deck and rule for Alakazam: last Boss's Orders replaced with a 4th Xerosic's Machinations, and play it when the opponent holds 8 or more cards instead of 10. Setup change: Alakazam decks were played by the practice opponent that saves its cards; the other real decks were played by v17                                  | random; v21; four Alakazam decks; 12 other real decks; four Crustle decks                                             | 1,000; 3,000; 300 each; 130 each; 200 each (v21 150 each) | 99.2%; 50.6%; average 91.2% (v21 got 86.8%); average 82.1% (v21 got 81.1%); average 73.2% (v21 got 71.8%)                                                  | Yes                                                                           | TBD                                                                                                                                                                                                                               | TBD     |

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
- I looked at the end of six v4 losses on Kaggle. In five, I ran out of Pokémon. In the sixth, I had 1 Prize card left
  to
  take but my deck was empty, probably because Hammer-lanche discards 6 cards each time.
- Crustle takes no damage from Pokémon ex, so Mega Abomasnow ex can't hurt it. In a 400-game test, my agent attacked it
  with
  Mega Abomasnow ex 990 times for 0 damage, using Hammer-lanche (which discards 6 of my own cards) for 899 of them.
  Crustle
  was the opponent's active Pokémon in 3 of my last 8 Kaggle losses.
- I went through v8's last 10 or so Kaggle games on Dec 24 and won 4 of 10. No opponent used Crustle, so the v8 rule may
  not come up often. I saw Metang, Genesect ex, Mega Excadrill ex, Raging Bolt ex, Mega Lucario ex, and my own deck's
  Pokémon.
- Snover and Mega Abomasnow ex are weak to Metal, so Metal decks do double damage to them. Metal is v8's worst practice
  matchup: 41.5% over 5,000 games, against 67.3% for Mega Lucario ex.
- Kaggle lets me download replays as JSON files, and they include both decks and every move. Each match is best of
  three.
  In five v10 losses (Dec 26: jesmidd, Haoyi Zhang7, Lucas Block, OneOne213, Lynn.yun), I won 2 games and lost 10. At
  least
  7 of the 10 ended with the opponent taking all their Prize cards. jesmidd and Lucas Block used the same Lucario deck.
- My homemade Crustle deck was far too easy. v10 won 48.6% against it, but only about 9% against OneOne213's real
  Crustle
  deck. Most of those losses were from an empty deck, because Ogerpon's Ability draws a card every time I use it.
- Replays of five v11 losses (Dec 27: Duo Trio, wdz1314520, やる気元気ミワハルキ 2nd ver., Devyanshi_Parihar,
  chikawa456): I won 2 games
  and lost 10, and 8 of the 10 were lost on Prize cards. My agent often ended its turn holding 5 or more Grass Energy.
- Swapping some of that Energy for Boss's Orders, Energy Switch, Jumbo Ice Cream or Night Stretcher didn't help.
- wdz1314520's Mega Froslass ex deck does 50 damage per card in the opponent's hand for 1 Energy, so holding cards made
  my
  agent an easy target. In ten replays, my opponents held 6.5 cards on average when I attacked, enough for that attack
  to
  knock out their active Pokémon 75% of the time.
- Smarter Boss's Orders targets (my idea: pull in the weakest Pokémon) didn't clearly beat v14. An early test that
  looked
  about 3 points better was probably luck.
- In 450 test games, v14's Mega Froslass ex ended 278 turns without attacking because it had no Energy. The likely cause
  is
  Wally's Compassion, which heals it but returns all its Energy to my hand, usually after I'd already attached for the
  turn.
- v15 replays (5 matches, 2 won and 3 lost): in the loss to Hangrui Jiao, my agent used the opponent's Stadium, Surfing
  Beach, on 11 turns. It swaps the active Water Pokémon with a benched one. On 5 of those turns it swapped a
  powered Mega Froslass ex for a Pokémon with no Energy and couldn't attack. I lost game 3 by one prize.
- v15 replays: in the loss to Jules Evers, Mega Froslass ex attacked Crustle 14 times for 0 damage. My v8 Crustle rules
  only cover Kyogre and Mega Abomasnow ex, so they do nothing for the new deck.
- Regular Froslass isn't a Pokémon ex, so Crustle can't block it. Adding two raised the average against three Crustle
  decks
  by about 8 to 10 points, but lowered it against ten other decks by about 4 to 6, so I didn't add them.
- The top player on the leaderboard (pengurei) uses almost the same deck as karthic Chockalingam S, who my v15 beat 2-1. Only
  one card is different. When my v17 played pengurei's deck, it won only 7.0% of 600 games against my own deck.
- Choosing search cards on purpose instead of at random (tested, not added) won 52.5% of 3,000 games against v17, but didn't
  raise the average against 14 real decks (76.5% against 77.0% for v17, 360 games each).
- v17 replays (5 lost matches, 2 games won and 10 lost): I looked at every Boss's Orders my agent played in ten real matches.
  In 7 of 24, it swapped to a target worth fewer prizes than one it could already knock out. Against André Salgado, it
  swapped away the Genesect ex that would have won the game, then lost next turn.
- v17 replays: Crustle beat me again (李文杰, 0-2), with 17 attacks for 0 damage. In game 1, Crustle was often alone, so
  Boss's Orders had nothing to pull in. In game 2, my agent used it twice while Snorunt was active and did only 10 damage.
- v19 replays (my ten latest matches, 2 won and 8 lost): the new Crustle plan worked in the one Crustle match, a 2-1 win
  against Antonio Cordeiro #2. In the two games I won, Mega Starmie ex knocked out three Crustles.
- v19 replays: my agent played Boss's Orders 30 times and never gave up a better knockout. Before v18, it did in 7 of 24.
- v19 replays: Staryu can get stuck as the active Pokémon. Against Kim Tae Heon, it attacked for 20 damage seven turns in a
  row in the deciding game while Mega Froslass ex waited on the bench. My agent never chooses to retreat there.
- v19 replays: three of the ten opponents played Alakazam decks, and I lost to all three.
- I lost all five of my real matches against Alakazam decks (2 games won, 10 lost). Its attack does 20 damage for every card in the
  opponent's own hand, and they usually held 15 to 25 cards, enough to knock out Mega Froslass ex in one hit.
- My local tests said I beat Alakazam about 95% of the time, because my practice opponent emptied its hand. With a practice
  opponent that saves its cards, v20 won about 66%.
- v21 replays (my ten latest matches, 4 won and 6 lost): up from 2 wins in the last ten. Against Alakazam I went 1-2 in
  matches, after losing all five before.
- v21 replays: Mega Froslass ex ended 10 turns with no Energy, 5 of them in one game. Some opponents used Boss's Orders to
  pull one without Energy into the active spot. More Energy, a Switch card and Hilda didn't clearly help in tests, so I
  didn't add them.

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

**v2 to v3 (Dec 23, 2026)**

- **What we noticed:** v2's "always use the last attack" rule fixed Snover and Kyogre but made Mega Abomasnow ex worse.
  It
  picked Frost Barrier (200) over Hammer-lanche (about 350 on average).
- **What we tried:** Use Hammer-lanche whenever it's offered, otherwise keep the v2 rule.
- **What went wrong:** I compared the attack IDs with `is` instead of `==`. No error, but v3 tied v2 (50.4%).
- **What fixed it:** `==` checks the value, `is` checks for the exact same object. With `==`, v3 beat v2 55.4% of the
  time.
- **What I learned:** The test has to be hard enough to show the change. v3 looked no better than v2 against random, and
  only playing them against each other showed the difference.

**v3 to v4 (Dec 23, 2026)**

- **What we noticed:** The agent was still answering "do you want to go first?" at random.
- **What we tried:** Claude tested several ideas against v3. Most barely helped, including the one we expected to matter
  (playing Pokémon first). Always going first won 58.7%.
- **What went wrong:** I compared the whole option to YES instead of `option.type`, so it kept answering at random.
- **What fixed it:** Adding `.type`. v4 beat v3 58.9% of the time.
- **What I learned:** All three of my silent bugs were the same mistake: comparing two different kinds of things. Now I
  ask
  "are both sides the same kind of thing?" whenever I write `==`. Also, the simplest rule can beat the clever ones.

**v4 to v5 (Dec 23 to 24, 2026)**

- **What we noticed:** v2 and v3 won more in local tests but didn't rate higher than v1 on Kaggle. So I looked at how
  six
  v4 games ended on Kaggle. In five, I had no Pokémon left, once with three Mega Abomasnow ex stuck in my hand.
- **What we tried:** The deck had only 6 Pokémon I could play directly and nothing to search for them. Adding more
  Kyogre
  made it worse. Swapping 4 Energy for 4 Poké Pad helped.
- **What happened:** v5 only won 53.3% against v4 locally, but on Kaggle it was at 373.7 while v4 was at 296.4. Ratings
  are
  noisy, but it's the best result so far.
- **What I learned:** Look at real losses before writing more rules. I spent three versions improving how the agent
  played
  its cards, when a big part of the problem was which cards it had.

**v5 to v6 (Dec 24, 2026)**

- **What we noticed:** In one Kaggle loss, I was 1 Prize card from winning but my deck was empty. Hammer-lanche discards
  6
  of my own cards every time.
- **What we tried:** Only use Hammer-lanche with more than 6 cards left. I picked 6 so there's still a card to draw next
  turn, and testing 0, 7, 12 and 18 didn't turn up anything clearly better.
- **What happened:** It tied v5 (50.0% over 6,000 games), but v6 lost to an empty deck 5 times and v5 did 34 times.
- **What I learned:** A change can do its job without moving the win rate. Empty decks are rare when my agent plays
  itself,
  so this was a bet on real opponents. It was also my first version with no bugs on the first try.

**v6 to v7 (Dec 24, 2026)**

- **What we noticed:** In one Kaggle loss, my active Mega Abomasnow ex had 8 Energy and my bench had 1. No attack in my
  deck
  needs more than 3.
- **What we tried:** Once the active Pokémon has 3 Energy, send the rest to the bench. Lots of other ideas failed first:
  Mega Kangaskhan ex and Night Stretcher both made the deck worse.
- **What went wrong:** I typed `optionType` instead of `OptionType`, which crashed. I also forgot the `>= 3`, which
  wouldn't
  have crashed at all. Python treats any number above 0 as true.
- **What happened:** The rule fires every time it should, but it's close to a tie with v6.
- **What I learned:** Fixing something that looks wrong doesn't always win more games. Early tests made this look like a
  bigger gain than it was, so I should confirm with new games before getting excited.

**v7 to v8 (Dec 24, 2026)**

- **What we noticed:** Two v6 losses on Kaggle ended with my deck empty and Crustle in front of me. Crustle takes no
  damage
  from Pokémon ex, so Mega Abomasnow ex was attacking a wall: 990 attacks for 0 damage in a test.
- **What we tried:** Use Kyogre, which isn't an ex. Power it up, bring it in after a knockout, and stop attacking
  Crustle
  with Mega Abomasnow ex. We built it in four small parts and tested each one.
- **What went wrong:** Two familiar bugs. I compared a whole Pokémon to an ID (missing `.id`), and wrote
  `and SelectContext.TO_ACTIVE` without saying what should equal it.
- **What happened:** 40.8% to 58.8% against the Crustle practice deck, and about the same against everything else.
- **What I learned:** My agent was following its rules perfectly, but the rules didn't know about Crustle. No amount of
  playing against my own deck would have shown me that. Also, the simple version won: retreating to Kyogre sounded
  important but didn't help at all.

**v8 to v9 (Dec 24, 2026)**

- **What we noticed:** I listed what my last 10 or so Kaggle opponents were using. Several were Metal decks, and my main
  Pokémon are weak to Metal. None used Crustle, which I had just spent v8 on.
- **What we tried:** Using Kyogre against Metal made things worse. A general rule helped in every matchup we tested:
  after
  a knockout, bring in the Pokémon with the most Energy instead of a random one.
- **What went wrong:** I mixed up the variable for which Pokémon was best with the one for how good it was. First it
  kept
  picking the last Pokémon on my bench, then it crashed because I returned the score instead of the position.
- **What happened:** 52.2% against v8, and 2 to 3 points better against Metal and Mega Lucario ex.
- **What I learned:** Look at which decks I actually play against, not just the ones that beat me. Losses made Crustle
  look
  more common than it is. I also learned a pattern I'll reuse: keep the best one so far, and replace it when something
  beats it.

**v9 to v10 (Dec 25, 2026)**

- **What we noticed:** After a full day on Kaggle, v6 and v8 were about even. Five versions in, my rating wasn't clearly
  moving, and Snover and Mega Abomasnow ex are weak to Metal, which I kept running into.
- **What we tried:** Claude built 258 decks around strong Pokémon and had my v9 agent play 241 of them against five
  practice decks. Teal Mask Ogerpon ex won by a lot, so we tuned that deck and I switched to it.
- **What happened:** 72.3% against v9 and 90.3% against Metal, with no code changes. That's the biggest jump since v2.
  Crustle
  is still about even, because Ogerpon is also a Pokémon ex and can't damage it.
- **What I learned:** I spent days improving how my agent played a mediocre deck. The deck mattered more than most of my
  rules. My code still mattered, though: the same agent could play a new deck right away, which made testing hundreds of
  them possible.
- **Update, one day later:** It carried over to Kaggle. v10 reached 445.8 while v9, with the same code and the old deck,
  was
  at 323.3. This time the gap grew over the day instead of disappearing.

**v10 to v11 (Dec 26, 2026)**

- **What we noticed:** I downloaded replays of five v10 losses. They include both decks, so I could finally test against
  real opponents. The homemade Crustle deck had been far too easy: v10 won 8.9% against the real one.
- **What we tried:** Adding Tapu Bulu, which can damage Crustle, made the other matchups worse. Drawing less when my
  deck
  is low helped in most of them. It's the same idea as my v6 rule.
- **What happened:** 8.9% to 25.7% against the real Crustle deck, and about 5 points better against Lucario and
  Alakazam.
  Still a losing matchup, but a much better one.
- **What I learned:** My tests are only as good as my practice opponents. An easy one told me I was fine when I wasn't.
  Two
  lines of code fixed more than a whole new Pokémon did, and it worked on the first try.

**v11 to v12 (Dec 26, 2026)**

- **What we noticed:** My v7 rule sends Energy to the bench once the active Pokémon has 3. That made sense for Mega
  Abomasnow ex, but Ogerpon does 30 more damage for every Energy, so the rule was holding it back.
- **What we tried:** My idea was to keep the Energy on Ogerpon whenever it's active. Instead of adding a new loop, I
  added
  one condition to the old rule.
- **What happened:** 52.3% against v11, and about even against the four real decks.
- **What I learned:** Old rules can go stale when something else changes. It's also often easier to change a rule than
  to
  add another one that overrides it.

**v12 to v13 (Dec 28, 2026)**

- **What we noticed:** One of the decks that beat v11 does 50 damage for every card in the opponent's hand. My agent
  hoards
  cards, so it was handing Mega Froslass ex huge attacks.
- **What we tried:** First, swapping some of my extra Energy for more useful cards. That looked obvious and didn't help.
  Then Claude had my agent play the deck that beat me, and it beat v12 63.9% of the time, so I switched to it.
- **What happened:** About even with v12 on average against seven real decks (76.3% and 75.4%), but with no terrible
  matchups. Crustle went from 21.6% and 41.0% to 60.2% and 53.6%.
- **What I learned:** Losing to something is a good way to find out it works. Also, a steady deck can be better than one
  that crushes some opponents and can't beat others. Next, my rules need to catch up: the agent still uses the wrong
  attack.

**v13 to v14 (Dec 28, 2026)**

- **What we noticed:** My v2 rule always uses the last attack, so Mega Froslass ex kept using Absolute Snow (150 damage)
  even when Resentful Refrain (50 per card in the opponent's hand) would have done much more.
- **What we tried:** Use Resentful Refrain when the opponent holds more than 3 cards. At exactly 3 the damage ties, and
  Absolute Snow also puts the opponent to sleep.
- **What happened:** 53.1% against v13, and about even against the real decks. It could matter more on Kaggle, where my
  opponents held 6.5 cards on average.
- **What I learned:** Work out the cutoff with math before testing it. It was also my third code change in a row (v11,
  v12 and v14) that worked on the first try.

**v14 to v15 (Dec 28, 2026)**

- **What we noticed:** We were looking for a better way to use Boss's Orders, and nothing clearly helped. While checking
  how the deck's other cards were played, we found that Mega Froslass ex often ended its turn with no Energy.
- **What we tried:** Wally's Compassion heals it but returns all its Energy to my hand. The agent attached Energy first
  and
  healed second, so it couldn't attack. Now it only heals first, and only when it has taken 100 or more damage.
- **What happened:** 60.5% against v14, my biggest gain from a code change since v2. Just never playing the card was
  worth 55.6%, and playing it in the right order got the rest.
- **What I learned:** The same card can hurt or help depending on the order you play it. Counting what my agent actually
  does each turn showed me a problem I'd never have guessed from the win rate.
- **Update, one day later:** On Kaggle, v15 was at 459.5 and v13 at 381.9 with the same deck, so the v14 and v15 rules
  look
  like they help against real opponents too. It's my highest rating after about a full day so far.

**v15 to v16 (Dec 29, 2026)**

- **What we noticed:** In a loss to Hangrui Jiao, my agent kept swapping out its powered Mega Froslass ex for a Pokémon
  with no Energy, then couldn't attack.
- **What we tried:** The swap came from the opponent's Stadium, Surfing Beach. The game lists it as an Ability, and my
  agent
  used every Ability it was offered. Now it skips any Ability that comes from a Stadium.
- **What happened:** 57.7% to 78.4% against that deck, and no real change against the other four or against v15. In a
  check
  of 150 games each, those four decks never offered a usable Stadium, so small differences there are luck.
- **What I learned:** Just because the game offers a move doesn't mean it helps me. "Use every Ability" was a fine rule
  for
  my old deck, but it also covered cards my opponent brought.

**v16 to v17 (Dec 29, 2026)**

- **What we noticed:** Mega Froslass ex attacked Crustle 14 times for 0 damage in one match. My old Crustle rules were
  written for a different deck.
- **What we tried:** Boss's Orders pulls one of the opponent's benched Pokémon into the active spot. Against Crustle
  decks, my
  agent now saves it until Crustle is in front, then pulls in the weakest Pokémon it can damage.
- **What happened:** 57.8% to 67.8% and 69.8% to 77.7% against two Crustle decks. It did nothing against Jules Evers's
  deck (about 10% either way), and the other ten decks stayed about the same.
- **What I learned:** I didn't need a new card, just a better time to play one I already had. I also kept mixing up
  whose
  cards I was looking at: my hand, my bench or the opponent's bench. The random agent test never caught it, because that
  opponent doesn't play Crustle.
- **Update, one day later:** v17 was at 486.1 and v15 at 452.6. It's my highest rating after about a full day so far, but a
  34-point gap could still be luck.

**v17 to v18 (Dec 30, 2026)**

- **What we noticed:** In ten real matches, 7 of my agent's 24 Boss's Orders plays gave up a more valuable knockout. One of
  them gave up a win.
- **What we tried:** My agent now estimates its damage, counts how many prizes each knockout is worth, and only swaps when it
  gets more prizes that way.
- **What happened:** About even with v17 in local games (50.4% over 4,000). An early test said 52.9%, but that was mostly luck.
- **What I learned:** My practice games can't show everything, because the opponents play by my own agent's rules. Real
  replays found a mistake that the win rate didn't.
- **Update, one day later:** v18 was at 515.9 and v17 at 464.5. That's my highest full-day rating and the first above 500,
  even though v18 only tied v17 in local games. A 51-point gap could still be partly luck.

**v18 to v19 (Dec 31, 2026)**

- **What we noticed:** Crustle beat me 0-2 in two of ten real matches. Mega Froslass ex can't damage it, so better rules
  alone weren't enough.
- **What we tried:** One Staryu and one Mega Starmie ex, whose Nebula Beam ignores Crustle's protection. I added rules to
  power it up, switch to it and search for it, only when I see a Crustle deck.
- **What happened:** 43.5% to 76.8% against four Crustle decks. It loses slightly to v18 head to head (47.5%), and the other
  15 decks stayed about the same.
- **What I learned:** Two cards mostly fixed a problem that my earlier rules couldn't. The rules still mattered: in testing,
  the new deck alone only reached about 52%.
- **Update, one day later:** v19 was at 506.3 and v18 had dropped from 515.9 to 491.4. They're too close to call, and v18's
  24-point drop in a day shows how much the ratings move.

**v19 to v20 (Jan 1, 2027)**

- **What we noticed:** In a deciding game, Staryu attacked for 20 damage seven turns in a row while Mega Froslass ex waited
  on the bench.
- **What we tried:** When Snorunt or Staryu is stuck in front, my agent now powers up a benched Mega Froslass ex and retreats
  into it.
- **What happened:** A small gain: 51.8% against v19 over 3,600 games. In games that start with Staryu, 79.8% to 81.2%. Both
  could be partly luck.
- **What I learned:** Adding cards for one problem can cause another, because v19's Staryu created this one. I also got the
  same "skip unless" logic wrong twice: flipping "A and B" gives "not A or not B".

**v20 to v21 (Jan 1, 2027)**

- **What we noticed:** I lost all five of my real matches against Alakazam. Its attack gets stronger with every card in the
  opponent's own hand, and they usually held 15 to 25.
- **What we tried:** Three Xerosic's Machinations, which make the opponent discard down to 3 cards, in place of three Boss's
  Orders. My agent saves them for Alakazam decks with 10 or more cards in hand.
- **What happened:** 67.1% to 87.4% against four Alakazam decks, and about the same against everything else.
- **What I learned:** My practice games said I beat Alakazam about 95% of the time, but the practice opponent was playing it
  badly. A test is only as good as the opponent, so we had to build a better one before we could fix this.
- **Update, one day later:** v21 was at 511.0 and v20 at 516.0, too close to call. Against Alakazam, I won 3 of the 4 real
  games where my agent played Xerosic's Machinations, and lost all 4 where it didn't.

**v21 to v22 (Jan 2, 2027)**

- **What we noticed:** In real Alakazam games, I went 3-1 when my agent played Xerosic's Machinations and 0-4 when it didn't.
- **What we tried:** A 4th copy, in place of my last Boss's Orders, and playing it at 8 cards instead of 10.
- **What happened:** 86.8% to 91.2% against four Alakazam decks, and about the same against everything else.
- **What I learned:** When a fix works in real matches, making it show up more often is a good next step. My gains are also
  getting smaller: v18 to v21 all ended up between 500 and 516.

**Big picture so far**

- Beating yourself isn't the same as beating other people. Local tests are good for catching bugs and comparing
  versions,
  but only Kaggle shows whether a change works against different decks.
- Most ideas don't work, even ones that sound obvious. Testing them first saved me from writing code for nothing.
- Small samples lie. The same agent won 83 of 100 games in one run and about 90% over 1,000.
- Kaggle ratings are noisy too. v5 and v6 play almost the same and tied locally, but v5 stopped at 387.2 and v6 was at
  281.0
  after 5 hours. A gap of 100 points isn't proof that one version is better. The next
  day proved it: v8's 99-point lead over v6 was gone (341.7 and 345.3). Give a version a full day before judging it.

## Credits

- **Kaggle provided:** the simulator (`agent/cg/`), the starter random agent (originally `agent/main.py`), and the
  sample Mega Abomasnow ex Water deck (`agent/deck.csv`).
- **I wrote:** the first README, the start of v1 (the `MOVE_PRIORITY` list and the main-turn check), the v2 and v3
  attack
  code, the v4 go-first rule, the v5
  deck edit, the v6 deck-count rule (including choosing 6),
  the v7 bench Energy rule,
  the v8 Crustle rules, the v9 replacement rule, switched to the v10 deck, and wrote the v11 low-deck
  rule and the v12 Ogerpon Energy rule (my idea), and
  switched to the v13 deck, and wrote the v14 attack
  rule (including working out the cutoff), the v15 Wally's Compassion rules, the v16 Stadium rule, and the v17 and
  v18 Boss's Orders rules, the v19 deck change and Starmie rules, the v20 retreat rule, and the v21 and v22 Xerosic changes. I also reviewed the Kaggle losses that led to v5 through v8, and listed the opponents that
  led to v9, and downloaded the replays that led to v11.
- **I also wrote:** the terminal replay viewer (`viewer/watch.py`), using the Rich library. Claude did the color and style
  pass.
- **wdz1314520 (Kaggle) built:** the Mega Froslass ex deck used in v13, taken from the replay of our match.
- **AI (Claude) helped with:** `build.sh`, the rest of the v1 loop, the evaluation scripts (`train/evaluate.py`,
  `train/random_agent.py`), most of the v1 to v22 strategy ideas, replay analysis, the deck search and v10 deck list,
  code outlines, hints and debugging for v2 to v4 and v7 to v9, the practice decks, the version vs
  version tests, code review, code comments, README updates, and this file.

## Screenshots

- Dec 23, 2026, 12:05 PM ET: Kaggle submissions page with v0 to v3 ratings (`Screenshot_2026-12-23_at_12.05.08PM.png`)
- Dec 23, 2026, 12:27 PM ET: same page, v3's first rating after 600 (`Screenshot_2026-12-23_at_12.27.15PM.png`)
- Dec 23, 2026, 7:11 PM ET: v0 to v4 ratings, v4 highest at 360.8 (`Screenshot_2026-12-23_at_7.11.42PM.png`)
- Dec 23, 2026, 10:59 PM ET: v4 loss to Duo Trio, no Pokémon left with 3 Mega Abomasnow ex in hand
  (`Screenshot_2026-12-23_at_10.59.26PM.png`)
- Dec 23, 2026, 11:00 to 11:01 PM ET: five more v4 losses: sarasibo, Wanchen Xu, 7N's Solo, Constantine Chenn,
  Pookimoonn (`Screenshot_2026-12-23_at_11.00.39PM.png`, `11.01.03PM`, `11.01.15PM`, `11.01.22PM`, `11.01.29PM`)
- Dec 24, 2026, 10:16 AM ET: v0 to v5 ratings, v5 highest at 373.7 (`Screenshot_2026-12-24_at_10.16.31AM.png`)
- Dec 24, 2026, 10:36 AM ET: four v5 losses, all with no Pokémon left: Impostor Professor Oak, Michael James Riambon,
  john inan, Giuseppe Gelfusa (`Screenshot_2026-12-24_at_10.36.31AM.png`, `10.36.40AM`, `10.36.47AM`, `10.36.53AM`)
- Dec 24, 2026, 10:52 AM ET: four v6 losses: idk and jesmidd (no Pokémon left), Sahil Gupta and AByT3s (empty deck
  against
  Crustle) (`Screenshot_2026-12-24_at_10.51.56AM.png`, `10.52.03AM`, `10.52.10AM`, `10.52.21AM`)
- Dec 24, 2026, 3:43 PM ET: v2 to v8 ratings, v8 at 380.2 and v6 at 281.0 (`Screenshot_2026-12-24_at_3.42.58PM.png`)
- Dec 25, 2026, 11:36 AM ET: v3 to v8 ratings, v6 (345.3) and v8 (341.7) about even
  (`Screenshot_2026-12-25_at_11.36.14AM.png`)
- Dec 25, 2026, 9:37 PM ET: last ratings before v10, v8 at 330.0 and v9 at 292.2
  (`Screenshot_2026-12-25_at_9.37.25PM.png`)
- Dec 26, 2026, 12:20 PM ET: v6 to v10 ratings, v10 highest at 412.6 and v9 at 358.1
  (`Screenshot_2026-12-26_at_12.20.07PM.png`)
- Dec 26, 2026, 8:39 PM ET: v11 just uploaded, v10 at 445.8 and v9 at 323.3 after about a day
  (`Screenshot_2026-12-26_at_8.39.03PM.png`)
- Dec 27, 2026, 9:41 PM ET: v8 to v11 ratings, v11 at 423.1 and v10 at 408.3 (`Screenshot_2026-12-27_at_9.41.17PM.png`)
- Dec 28, 2026, 1:11 PM ET: v10, v11 and v13 ratings, v13 at 501.3 after 33 minutes
  (`Screenshot_2026-12-28_at_1.11.45PM.png`)
- Dec 29, 2026, 11:07 AM ET: v9 to v15 ratings, v15 at 459.5 and v13 at 381.9 after about a day
  (`Screenshot_2026-12-29_at_11.07.18AM.png`)
- Dec 29, 2026, 12:08 PM ET: v17 just uploaded at 600.0, v15 at 462.1, v13 stopped at 373.8
  (`Screenshot_2026-12-29_at_12.07.56PM.png`)
- Dec 30, 2026, 10:04 AM ET: v11 to v17 ratings, v17 at 486.1 and v15 at 452.6
  (`Screenshot_2026-12-30_at_10.04.29AM.png`)
- Dec 30, 2026, 12:24 PM ET: v18 just uploaded (pending), v17 at 484.9, v15 at 444.3
  (`Screenshot_2026-12-30_at_12.24.04PM.png`)
- Dec 31, 2026, 12:14 PM ET: v10 to v18 ratings, v18 at 515.9 and v17 at 464.5
- Jan 1, 2027, 12:38 PM ET: v13 to v19 ratings, v19 at 506.3 and v18 at 491.4
- Jan 2, 2027, 3:30 PM ET: v17 to v21 ratings, v21 at 511.0 and v20 at 516.0
  (`Screenshot_2027-01-02_at_3.28.53PM.png`)
