"""Mana pip counting, Karsten math, and land recommendations."""

import re
from collections import defaultdict


COLORS = ["W", "U", "B", "R", "G"]
COLOR_NAMES = {"W": "White", "U": "Blue", "B": "Black", "R": "Red", "G": "Green"}
BASIC_LAND_NAMES = {"W": "Plains", "U": "Island", "B": "Swamp", "R": "Mountain", "G": "Forest"}

# Hybrid mana patterns: (regex, [colors to credit])
HYBRID_PATTERNS = [
    (r"\{W/U\}", ["W", "U"]), (r"\{W/B\}", ["W", "B"]),
    (r"\{W/R\}", ["W", "R"]), (r"\{W/G\}", ["W", "G"]),
    (r"\{U/B\}", ["U", "B"]), (r"\{U/R\}", ["U", "R"]),
    (r"\{U/G\}", ["U", "G"]), (r"\{B/R\}", ["B", "R"]),
    (r"\{B/G\}", ["B", "G"]), (r"\{R/G\}", ["R", "G"]),
    (r"\{2/W\}", ["W"]), (r"\{2/U\}", ["U"]),
    (r"\{2/B\}", ["B"]), (r"\{2/R\}", ["R"]), (r"\{2/G\}", ["G"]),
]


def count_pips(mana_cost: str) -> dict[str, float]:
    """Count colored mana pips in a mana cost string.

    Hybrid pips count as 0.5 for each color involved.
    """
    pips: dict[str, float] = defaultdict(float)
    if not mana_cost:
        return dict(pips)

    for color in COLORS:
        pips[color] = mana_cost.count("{" + color + "}")

    for pattern, colors in HYBRID_PATTERNS:
        count = len(re.findall(pattern, mana_cost))
        for color in colors:
            pips[color] += count * 0.5

    # Only include colors with pips > 0
    return {c: v for c, v in pips.items() if v > 0}


def pip_distribution(pips: dict[str, float]) -> dict[str, float]:
    """Convert pip counts to percentages."""
    total = sum(pips.values())
    if total == 0:
        return {}
    return {c: (v / total) * 100 for c, v in pips.items()}


def karsten_land_count(avg_cmc: float, mana_producers: int = 0) -> int:
    """Recommended land count using Commander.Land formula.

    Formula: Lands = 31.42 + (3.13 × avg CMC) − (0.28 × mana producers)
    """
    return round(31.42 + (3.13 * avg_cmc) - (0.28 * mana_producers))


def recommend_basics(
    pip_dist: dict[str, float],
    target_lands: int,
    nonbasic_lands: int,
) -> dict[str, int]:
    """Recommend basic land counts based on pip distribution.

    Args:
        pip_dist: Color percentages from pip_distribution().
        target_lands: Total land slots in the deck.
        nonbasic_lands: Number of nonbasic lands already in the deck.

    Returns:
        Dict mapping basic land type names (e.g., "Plains") to counts.
    """
    basics_to_add = max(0, target_lands - nonbasic_lands)
    if not pip_dist or basics_to_add == 0:
        return {}

    recs = {}
    for color, pct in pip_dist.items():
        count = round(basics_to_add * (pct / 100))
        if count > 0 and color in BASIC_LAND_NAMES:
            recs[BASIC_LAND_NAMES[color]] = count

    # Adjust rounding errors to hit exact total
    total_assigned = sum(recs.values())
    if total_assigned != basics_to_add and recs:
        # Add/subtract 1 from the color with the highest percentage
        top_land = max(recs, key=lambda k: recs[k])
        recs[top_land] += basics_to_add - total_assigned

    return recs


def analyze_deck_mana(card_data: list[dict], deck_colors: list[str], target_lands: int) -> dict:
    """Run full mana analysis on a list of fetched card data.

    Args:
        card_data: List of dicts from scryfall.fetch_card() (non-land cards only).
        deck_colors: Expected colors for this deck (e.g., ["W", "U", "G"]).
        target_lands: Target number of lands.

    Returns:
        Analysis dict with pips, distribution, average CMC, and recommendations.
    """
    total_pips: dict[str, float] = defaultdict(float)
    total_cmc = 0.0
    card_count = 0
    not_found = []

    for card in card_data:
        if not card.get("found"):
            not_found.append(card.get("name", "unknown"))
            continue

        pips = count_pips(card.get("mana_cost", ""))
        for color, count in pips.items():
            total_pips[color] += count

        total_cmc += card.get("cmc", 0)
        card_count += 1

    avg_cmc = total_cmc / card_count if card_count > 0 else 0.0
    dist = pip_distribution(dict(total_pips))

    return {
        "total_pips": dict(total_pips),
        "pip_distribution": dist,
        "avg_cmc": round(avg_cmc, 2),
        "karsten_recommended_lands": karsten_land_count(avg_cmc),
        "target_lands": target_lands,
        "not_found": not_found,
        "card_count": card_count,
    }
