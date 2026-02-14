"""Generate markdown analysis reports."""

import json
import os

from mtg_commander.mana import COLOR_NAMES, BASIC_LAND_NAMES


def generate_report(config, analyses: dict[str, dict], dfc_data: dict[str, list], output_dir: str) -> str:
    """Generate a cross-deck analysis report in markdown.

    Args:
        config: ProjectConfig instance.
        analyses: Dict mapping deck name to analysis dict from mana.analyze_deck_mana().
        dfc_data: Dict mapping deck name to list of DFC land dicts.
        output_dir: Directory for output files.

    Returns:
        Markdown report as a string.
    """
    lines = [
        f"# {config.name} - Analysis Report",
        "",
        f"*{config.description}*" if config.description else "",
        "",
    ]

    # Summary table
    lines.append("## Mana Analysis Summary")
    lines.append("")
    lines.append("| Deck | Avg CMC | Target Lands | Karsten Rec. | Colors |")
    lines.append("|------|---------|-------------|--------------|--------|")

    for deck in config.decks:
        analysis = analyses.get(deck.name, {})
        colors = ", ".join(COLOR_NAMES.get(c, c) for c in deck.colors)
        avg_cmc = analysis.get("avg_cmc", "-")
        karsten = analysis.get("karsten_recommended_lands", "-")
        lines.append(f"| {deck.name} | {avg_cmc} | {deck.target_lands} | {karsten} | {colors} |")

    lines.append("")

    # Pip distribution table
    lines.append("## Color Pip Distribution")
    lines.append("")
    lines.append("| Deck | " + " | ".join(f"{COLOR_NAMES[c]} ({c})" for c in ["W", "U", "B", "R", "G"]) + " |")
    lines.append("|------" + "|-------" * 5 + "|")

    for deck in config.decks:
        analysis = analyses.get(deck.name, {})
        dist = analysis.get("pip_distribution", {})
        row = f"| {deck.name} "
        for c in ["W", "U", "B", "R", "G"]:
            val = dist.get(c, 0)
            row += f"| {val:.1f}% " if val > 0 else "| - "
        row += "|"
        lines.append(row)

    lines.append("")

    # Per-deck details
    lines.append("## Per-Deck Details")
    lines.append("")

    for deck in config.decks:
        analysis = analyses.get(deck.name, {})
        lines.append(f"### {deck.name} - {deck.commander}")
        if deck.partner:
            lines.append(f"Partner: {deck.partner}")
        if deck.theme:
            lines.append(f"*Theme: {deck.theme}*")
        lines.append("")

        # Pip counts
        pips = analysis.get("total_pips", {})
        if pips:
            lines.append("**Pip Counts:**")
            for c in ["W", "U", "B", "R", "G"]:
                if c in pips and pips[c] > 0:
                    lines.append(f"- {COLOR_NAMES[c]}: {pips[c]:.1f}")
            lines.append("")

        # Cards not found
        not_found = analysis.get("not_found", [])
        if not_found:
            lines.append(f"**Cards not found in Scryfall ({len(not_found)}):**")
            for card in not_found:
                lines.append(f"- {card}")
            lines.append("")

        # DFC lands
        dfcs = dfc_data.get(deck.name, [])
        if dfcs:
            lines.append("**DFC Spell-Lands:**")
            for dfc in dfcs:
                lines.append(f"- {dfc['front_name']} -> {dfc['back_name']} ({dfc['back_type']})")
            lines.append("")

        lines.append("---")
        lines.append("")

    report_text = "\n".join(lines)

    # Write report
    report_path = os.path.join(output_dir, "report.md")
    os.makedirs(output_dir, exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    return report_text
