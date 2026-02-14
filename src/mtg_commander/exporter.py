"""Export decklists to platform-specific formats (Moxfield, Archidekt)."""

from mtg_commander.parser import parse_decklist


def export_moxfield(decklist_path: str, commander: str, partner: str | None = None) -> str:
    """Generate Moxfield import text from a decklist file.

    Format:
        1 Commander Name *CMDR*
        1 Card Name
    """
    cards = parse_decklist(decklist_path)
    lines = []

    commander_names = {commander.lower()}
    if partner:
        commander_names.add(partner.lower())

    for card in cards:
        tag = " *CMDR*" if card["name"].lower() in commander_names else ""
        lines.append(f"{card['quantity']} {card['name']}{tag}")

    return "\n".join(lines)


def export_archidekt(decklist_path: str, commander: str, partner: str | None = None) -> str:
    """Generate Archidekt import text from a decklist file.

    Format:
        1x Card Name [Category]
    Archidekt uses category tags in brackets.
    """
    cards = parse_decklist(decklist_path)
    lines = []

    commander_names = {commander.lower()}
    if partner:
        commander_names.add(partner.lower())

    # Map our sections to Archidekt categories
    section_map = {
        "COMMANDER": "Commander",
        "CREATURES": "Creature",
        "INSTANTS": "Instant",
        "SORCERIES": "Sorcery",
        "BOARD WIPES": "Sorcery",
        "ENCHANTMENTS": "Enchantment",
        "ARTIFACTS": "Artifact",
        "PLANESWALKERS": "Planeswalker",
        "LANDS": "Land",
    }

    for card in cards:
        category = section_map.get(card["section"], "")
        if card["name"].lower() in commander_names:
            category = "Commander"
        cat_tag = f" [{category}]" if category else ""
        lines.append(f"1x {card['name']}{cat_tag}")

    return "\n".join(lines)
