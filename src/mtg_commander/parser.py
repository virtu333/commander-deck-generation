"""Parse card list and decklist text files."""

import re
from collections import defaultdict


def _detect_section(line: str) -> str | None:
    """Detect section from a header line. Returns section name or None."""
    lower = line.lower()
    if "commander" in lower:
        return "COMMANDER"
    if "creature" in lower:
        return "CREATURES"
    if "instant" in lower:
        return "INSTANTS"
    if "sorceri" in lower:
        return "SORCERIES"
    if "board wipe" in lower:
        return "BOARD WIPES"
    if "enchant" in lower:
        return "ENCHANTMENTS"
    if "artifact" in lower:
        return "ARTIFACTS"
    if "land" in lower:
        return "LANDS"
    if "planeswalker" in lower:
        return "PLANESWALKERS"
    if "note" in lower or "duplicate" in lower:
        return "SKIP"
    if "verification" in lower or "mana source" in lower or "change" in lower:
        return "SKIP"
    return None


def parse_card_list(filepath: str) -> dict[str, list[str]]:
    """Parse a raw card list (one card per line, no quantities).

    Returns dict mapping section names to lists of card names.
    """
    cards: dict[str, list[str]] = defaultdict(list)
    current_section = "OTHER"

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            # Check for section headers
            if not line or line.startswith("#") or line.startswith("==="):
                detected = _detect_section(line)
                if detected:
                    current_section = detected
                continue

            if current_section == "SKIP":
                continue

            # Skip non-card lines
            if line.startswith("-") or line.startswith("Theme:"):
                continue
            if ":" in line and len(line.split(":")[0]) > 30:
                continue

            # Clean card name
            card_name = re.sub(r"^[-*•]\s*", "", line)
            if len(card_name) < 2:
                continue

            cards[current_section].append(card_name)

    return dict(cards)


def parse_decklist(filepath: str) -> list[dict]:
    """Parse a decklist with quantities (e.g., '1 Card Name').

    Returns list of dicts with keys: quantity, name, section.
    """
    cards = []
    current_section: str | None = None

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            # Detect section headers
            if line.startswith("===") and "===" in line[3:]:
                match = re.search(r"===\s*(.+?)\s*===", line)
                if match:
                    detected = _detect_section(match.group(1))
                    current_section = detected if detected != "SKIP" else None
                continue

            if not current_section:
                continue
            if line.startswith("//") or line.startswith("---"):
                continue
            if ":" in line[:20]:
                continue
            if not line or line.startswith("#"):
                continue

            # Parse "N Card Name"
            match = re.match(r"^(\d+)\s+(.+)$", line)
            if match:
                cards.append({
                    "quantity": int(match.group(1)),
                    "name": match.group(2).strip(),
                    "section": current_section,
                })

    return cards
