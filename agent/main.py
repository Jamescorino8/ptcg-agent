import os
import random

from cg.api import Observation, to_observation_class, SelectType, OptionType, SelectContext, AreaType, all_card_data

# Main-turn move order: develop the board first (evolve, attach Energy,
# play cards, use Abilities), then attack, which ends the turn.
# Retreat is last so the agent never retreats instead of attacking or ending.
MOVE_PRIORITY = [
    OptionType.EVOLVE,
    OptionType.ATTACH,
    OptionType.PLAY,
    OptionType.ABILITY,
    OptionType.ATTACK,
    OptionType.END,
    OptionType.RETREAT,
]

CARDS = {card.cardId: card for card in all_card_data()}

# Attack and card IDs, from cg/api.py (all_attack, all_card_data)
HAMMER_LANCHE = 1046  # attack ID: Mega Abomasnow ex's strongest attack on average
CRUSTLE = 345
KYOGRE = 721
MEGA_ABOMASNOW = 723
ALAKAZAM_LINE = (741, 742, 743)
OGERPON = 96
WALLY = 1229
SNORUNT = 860
MEGA_FROSLASS = 861
DWEBBLE = 344
BOSS_ORDERS = 1182
XEROSIC = 1197
STARYU = 1030
MEGA_STARMIE = 1031
WATER_ENERGY = 3


def read_deck_csv() -> list[int]:
    """Read deck.csv.

    Returns:
        list[int]: A list of card IDs in the deck.
    """
    file_path = "deck.csv"
    if not os.path.exists(file_path):
        file_path = "/kaggle_simulations/agent/" + file_path
    with open(file_path, "r") as file:
        csv = file.read().split("\n")
    deck = []
    for i in range(60):
        deck.append(int(csv[i]))
    return deck


def prize_value(card_id):
    card = CARDS[card_id]
    if card.megaEx:
        return 3
    elif card.ex:
        return 2
    return 1


def knockout_prizes(pokemon, damage):
    if pokemon.id == CRUSTLE or pokemon.hp > damage:
        return 0
    return prize_value(pokemon.id)


def estimate_damage(obs, me, opponent):
    energy = len(me.active[0].energies)
    if not obs.current.energyAttached and any(p.id == WATER_ENERGY for p in me.hand):
        energy += 1
    if me.active[0].id != MEGA_FROSLASS or energy == 0:
        return 0
    damage = 50 * opponent.handCount
    if energy >= 3:
        damage = damage if damage > 150 else 150
    return damage


def searched_card(obs, me, option):
    if option.area == AreaType.DECK:
        return obs.select.deck[option.index]
    if option.area == AreaType.DISCARD:
        return me.discard[option.index]
    return None


def agent(obs_dict: dict) -> list[int]:
    """Implement Your Pokémon Trading Card Game Agent.

    Each element in the returned list must be >= 0 and < len(obs.select.option).
    The list length must be between obs.select.minCount and obs.select.maxCount (inclusive), with no duplicate elements.

    Returns:
        list[int]: A list of option index.
    """
    obs: Observation = to_observation_class(obs_dict)
    if obs.select == None:
        # In the initial selection, the obs.select is None, and it is necessary to return the deck.
        # The deck is a list of 60 card IDs.
        # The deck must comply with the Pokémon Trading Card Game rules.
        return read_deck_csv()

    me = obs.current.players[obs.current.yourIndex]
    opponent = obs.current.players[1 - obs.current.yourIndex]

    # Crustle takes no damage from Pokémon ex, so use Kyogre against it instead:
    # power it up, bring it in after a knockout, and never attack with Mega Abomasnow.
    facing_crustle = any(p and p.id == CRUSTLE for p in opponent.active)
    crustle_seen = any(p and p.id in (CRUSTLE, DWEBBLE) for p in opponent.active + opponent.bench)
    alakazam_seen = any(p and p.id in ALAKAZAM_LINE for p in opponent.active + opponent.bench + opponent.discard)

    # Mega Froslass: 50 damage per card in the opponent's hand. Its other attack always does 150.
    RESENTFUL_REFRAIN = 1240

    if crustle_seen and obs.select.context == SelectContext.TO_HAND:
        owned = [card.id for card in me.active + me.bench + me.hand if card]
        for i, option in enumerate(obs.select.option):
            card = searched_card(obs, me, option)
            if card and card.id in [STARYU, MEGA_STARMIE] and card.id not in owned:
                return [i]

    if not crustle_seen and obs.select.context == SelectContext.TO_HAND:
        good = []
        for i, option in enumerate(obs.select.option):
            card = searched_card(obs, me, option)
            if card and card.id not in [STARYU, MEGA_STARMIE]:
                good.append(i)
        if good:
            return random.sample(good, min(len(good), obs.select.maxCount))

    # Going first wins more often with this deck, so always say yes.
    if obs.select.context == SelectContext.IS_FIRST:
        for i, option in enumerate(obs.select.option):
            if option.type == OptionType.YES:
                return [i]

    if facing_crustle and obs.select.context in [SelectContext.TO_ACTIVE, SelectContext.SWITCH]:
        for i, option in enumerate(obs.select.option):
            if option.playerIndex != obs.current.yourIndex:
                continue
            pokemon = me.bench[option.index]
            if pokemon.id == MEGA_STARMIE and len(pokemon.energies) >= 2:
                return [i]

    if facing_crustle and obs.select.context == SelectContext.TO_ACTIVE:
        for i, option in enumerate(obs.select.option):
            if me.bench[option.index].id == KYOGRE:
                return [i]

    choosing_mine = bool(obs.select.option and obs.select.option[0].playerIndex == obs.current.yourIndex)

    # After a knockout or a retreat, bring in the Pokémon with the most Energy (3 is enough to attack).
    # HP breaks ties.
    if obs.select.context in [SelectContext.TO_ACTIVE, SelectContext.SWITCH] and choosing_mine:
        best = 0
        best_score = -1
        for i, option in enumerate(obs.select.option):
            pokemon = me.bench[option.index]
            score = min(len(pokemon.energies), 3) * 1000 + pokemon.hp
            if score > best_score:
                best = i
                best_score = score
        return [best]

    # After Boss's Orders, pull in the opponent's weakest benched Pokémon that isn't a Crustle.
    if facing_crustle and obs.select.context == SelectContext.SWITCH:
        best = None
        lowest_hp = 9999
        for i, option in enumerate(obs.select.option):
            if option.playerIndex == obs.current.yourIndex:
                continue
            pokemon = opponent.bench[option.index]
            if pokemon.id != CRUSTLE and pokemon.hp < lowest_hp:
                best = i
                lowest_hp = pokemon.hp
        if best is not None:
            return [best]

    # After Boss's Orders, pull in the Pokémon worth the most prizes that I can knock out.
    if not facing_crustle and obs.select.context == SelectContext.SWITCH:
        damage = estimate_damage(obs, me, opponent)
        best = None
        best_score = None
        for i, option in enumerate(obs.select.option):
            if option.playerIndex == obs.current.yourIndex:
                continue
            pokemon = opponent.bench[option.index]
            score = (knockout_prizes(pokemon, damage) * 1000) - pokemon.hp
            if best is None or score > best_score:
                best = i
                best_score = score
        if best is not None:
            return [best]

    # Main turn: find the first move type in MOVE_PRIORITY that is available.
    # Attack: use Hammer-lanche if offered and more than 6 cards are left in the deck
    # (it discards 6), otherwise the last attack listed.
    # Attach: once the active Pokémon isn't Ogerpon and has 3+ Energy, attach to the bench instead.
    # Other move types: take the first option.
    # If none match (e.g. only DISCARD is offered), fall through to random.
    if obs.select.type == SelectType.MAIN:
        # Alakazam does 20 damage per card in its owner's hand, so make them discard down to 3.
        if alakazam_seen and opponent.handCount >= 10:
            for i, option in enumerate(obs.select.option):
                if option.type == OptionType.PLAY and me.hand[option.index].id == XEROSIC:
                    return [i]
        # Crustle is in front: play Boss's Orders if there's something else to pull in.
        if facing_crustle and any(p and p.id != CRUSTLE for p in opponent.bench):
            for i, option in enumerate(obs.select.option):
                if option.type == OptionType.PLAY and me.hand[option.index].id == BOSS_ORDERS:
                    return [i]
        # Play Boss's Orders only if it gets a more valuable knockout than their active Pokémon.
        damage = estimate_damage(obs, me, opponent)
        active_prizes = knockout_prizes(opponent.active[0], damage)
        bench_prizes = max((knockout_prizes(p, damage) for p in opponent.bench), default=0)
        if not facing_crustle and bench_prizes > active_prizes:
            for i, option in enumerate(obs.select.option):
                if option.type == OptionType.PLAY and me.hand[option.index].id == BOSS_ORDERS:
                    return [i]
        # Wally's Compassion heals Froslass but returns its Energy to hand,
        # so only play it before attaching for the turn. It's skipped everywhere else.
        damage_taken = me.active[0].maxHp - me.active[0].hp
        if not obs.current.energyAttached and me.active[0].id == MEGA_FROSLASS and damage_taken >= 100:
            for i, option in enumerate(obs.select.option):
                if option.type == OptionType.PLAY and me.hand[option.index].id == WALLY:
                    return [i]
        # Mega Starmie's attack ignores Crustle's protection, so power it up when I see Crustle.
        if crustle_seen:
            for i, option in enumerate(obs.select.option):
                if option.type != OptionType.ATTACH or me.hand[option.index].id != WATER_ENERGY:
                    continue
                target = me.bench[option.inPlayIndex] if option.inPlayArea == AreaType.BENCH else me.active[0]
                if target.id in [STARYU, MEGA_STARMIE] and len(target.energies) < 3:
                    return [i]

        starmie_ready = any(p.id == MEGA_STARMIE and len(p.energies) >= 3 for p in me.bench)
        if facing_crustle and starmie_ready and me.active[0].id != MEGA_STARMIE:
            for i, option in enumerate(obs.select.option):
                if option.type == OptionType.RETREAT:
                    return [i]

        # A stuck Snorunt or Staryu does almost no damage, so power up benched Froslass and swap it in.
        active = me.active[0]
        can_evolve = any(
            option.type == OptionType.EVOLVE and option.inPlayArea == AreaType.ACTIVE for option in obs.select.option)
        froslass_ready = any(p.id == MEGA_FROSLASS and len(p.energies) >= 1 for p in me.bench)
        if active.id in (SNORUNT, STARYU) and not can_evolve and not facing_crustle:
            if froslass_ready:
                for i, option in enumerate(obs.select.option):
                    if option.type == OptionType.RETREAT:
                        return [i]
            elif len(active.energies) >= 1:
                for i, option in enumerate(obs.select.option):
                    if not option.type == OptionType.ATTACH or not me.hand[option.index].id == WATER_ENERGY:
                        continue
                    elif not option.inPlayArea == AreaType.BENCH:
                        continue
                    if me.bench[option.inPlayIndex].id == MEGA_FROSLASS:
                        return [i]

        for move_type in MOVE_PRIORITY:
            matches = []
            for i, option in enumerate(obs.select.option):
                # Save Xerosic's Machinations for the Alakazam rule above.
                if option.type == OptionType.PLAY and me.hand[option.index].id == XEROSIC:
                    continue
                if option.type == OptionType.PLAY and me.hand[option.index].id == WALLY:
                    continue
                # Skip Stadium Abilities. The opponent's Surfing Beach swapped out my powered Pokémon.
                if option.type == OptionType.ABILITY and option.area == AreaType.STADIUM:
                    continue
                # Against Crustle decks, save Boss's Orders for the rule above.
                if option.type == OptionType.PLAY and me.hand[option.index].id == BOSS_ORDERS and crustle_seen:
                    continue
                # Don't swap away a better knockout.
                if option.type == OptionType.PLAY and me.hand[
                    option.index].id == BOSS_ORDERS and active_prizes > bench_prizes:
                    continue
                if option.type == move_type:
                    matches.append(i)
            if matches:
                # Ogerpon's Ability draws a card, so stop using it before the deck runs out.
                if move_type == OptionType.ABILITY and me.deckCount <= 20:
                    continue
                if move_type == OptionType.ATTACH:
                    if facing_crustle and me.active[0].id != KYOGRE:
                        for i in matches:
                            option = obs.select.option[i]
                            if option.inPlayArea == AreaType.BENCH and me.bench[option.inPlayIndex].id == KYOGRE:
                                return [i]
                    if len(me.active[0].energies) >= 3 and me.active[0].id != OGERPON:
                        for i in matches:
                            if obs.select.option[i].inPlayArea == AreaType.BENCH:
                                return [i]
                if move_type == OptionType.ATTACK:
                    if facing_crustle and me.active[0].id == MEGA_ABOMASNOW:
                        continue
                    cards_left = me.deckCount
                    for i in matches:
                        if obs.select.option[i].attackId == RESENTFUL_REFRAIN and opponent.handCount > 3:
                            return [i]
                        if obs.select.option[i].attackId == HAMMER_LANCHE and cards_left > 6:
                            return [i]
                    return [matches[-1]]
                return [matches[0]]

    return random.sample(list(range(len(obs.select.option))), obs.select.maxCount)  # select randomly
