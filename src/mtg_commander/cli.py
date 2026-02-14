"""CLI entry point for mtg-commander."""

import json
import os

import click
import yaml

from mtg_commander.config import load_config
from mtg_commander.mana import (
    BASIC_LAND_NAMES,
    COLOR_NAMES,
    analyze_deck_mana,
    count_pips,
    pip_distribution,
    recommend_basics,
)
from mtg_commander.parser import parse_card_list, parse_decklist
from mtg_commander.scryfall import fetch_card
from mtg_commander.exporter import export_moxfield, export_archidekt
from mtg_commander.report import generate_report


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Build and analyze personalized Magic: The Gathering Commander decks."""
    pass


# ── init ─────────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--dir", "target_dir", default=".", help="Directory to scaffold the project in.")
def init(target_dir: str):
    """Create a new deck project with starter config and empty card files."""
    target_dir = os.path.abspath(target_dir)

    click.echo("MTG Commander Deck Builder -- Project Setup\n")

    project_name = click.prompt("Project name", default="My Commander Decks")
    num_decks = click.prompt("How many decks?", type=int, default=2)

    decks = []
    for i in range(num_decks):
        click.echo(f"\n--- Deck {i + 1} ---")
        name = click.prompt("  Person's name")
        commander = click.prompt("  Commander")
        colors_raw = click.prompt("  Colors (e.g., W U G)", default="")
        colors = [c.upper() for c in colors_raw.split() if c.upper() in "WUBRG"]
        theme = click.prompt("  Theme (optional)", default="")

        decks.append({
            "name": name,
            "commander": commander,
            "colors": colors,
            "theme": theme or None,
            "card_list": f"{name.lower()}/cards.txt",
        })

    # Build YAML config
    config = {
        "project": {
            "name": project_name,
            "budget_limit": 5.0,
            "power_level": "casual-to-mid",
        },
        "defaults": {
            "target_lands": 38,
        },
        "decks": decks,
    }

    config_path = os.path.join(target_dir, "decks.yaml")
    os.makedirs(target_dir, exist_ok=True)

    with open(config_path, "w", encoding="utf-8") as f:
        yaml.dump(config, f, default_flow_style=False, sort_keys=False)

    # Create card list files
    for deck in decks:
        card_dir = os.path.join(target_dir, os.path.dirname(deck["card_list"]))
        card_path = os.path.join(target_dir, deck["card_list"])
        os.makedirs(card_dir, exist_ok=True)

        with open(card_path, "w", encoding="utf-8") as f:
            f.write(f"{deck['name'].upper()}'S DECK - {deck['commander']}\n")
            f.write(f"Theme: {deck.get('theme', '')}\n\n")
            f.write("=== COMMANDER ===\n")
            f.write(f"{deck['commander']}\n\n")
            f.write("=== CREATURES ===\n\n")
            f.write("=== INSTANTS ===\n\n")
            f.write("=== SORCERIES ===\n\n")
            f.write("=== ENCHANTMENTS ===\n\n")
            f.write("=== ARTIFACTS ===\n\n")
            f.write("=== LANDS ===\n")

    click.echo(f"\nDone: Project created at {target_dir}")
    click.echo(f"   Config: {config_path}")
    click.echo(f"   Card lists: {len(decks)} files created")
    click.echo("\nNext steps:")
    click.echo("  1. Fill in each card list file with your cards")
    click.echo("  2. Run: mtg-commander analyze --config decks.yaml")


# ── analyze ──────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--config", "config_path", default="decks.yaml", help="Path to decks.yaml.")
@click.option("--deck", "deck_name", default=None, help="Analyze a single deck by name.")
def analyze(config_path: str, deck_name: str | None):
    """Run mana analysis on all decks (or a specific deck)."""
    cfg = load_config(config_path)
    output_dir = os.path.join(cfg.config_dir, "output")
    os.makedirs(output_dir, exist_ok=True)

    decks_to_process = cfg.decks
    if deck_name:
        decks_to_process = [d for d in cfg.decks if d.name.lower() == deck_name.lower()]
        if not decks_to_process:
            click.echo(f"Deck '{deck_name}' not found in config. Available: {', '.join(d.name for d in cfg.decks)}")
            return

    all_analyses = {}

    for deck in decks_to_process:
        click.echo(f"\n{'=' * 60}")
        click.echo(f"Analyzing {deck.name} - {deck.commander}")
        click.echo(f"{'=' * 60}")

        cards = parse_card_list(deck.card_list)

        # Gather non-land cards for pip analysis
        nonland_cards = []
        for section, card_names in cards.items():
            if section == "LANDS":
                continue
            nonland_cards.extend(card_names)

        land_count = len(cards.get("LANDS", []))

        click.echo(f"Found {len(nonland_cards)} non-land cards, {land_count} lands listed")
        click.echo(f"Fetching card data from Scryfall...")

        card_data = []
        for i, name in enumerate(nonland_cards):
            click.echo(f"  [{i + 1}/{len(nonland_cards)}] {name[:50]}...", nl=False)
            data = fetch_card(name)
            card_data.append(data)
            status = "OK" if data["found"] else "NOT FOUND"
            click.echo(f" {status}")

        analysis = analyze_deck_mana(card_data, deck.colors, deck.target_lands)
        analysis["deck_name"] = deck.name
        analysis["lands_listed"] = land_count
        all_analyses[deck.name] = analysis

        # Print summary
        click.echo(f"\nAvg CMC: {analysis['avg_cmc']}")
        click.echo(f"Karsten recommended lands: {analysis['karsten_recommended_lands']}")
        click.echo(f"Pip distribution:")
        for color, pct in sorted(analysis["pip_distribution"].items(), key=lambda x: -x[1]):
            click.echo(f"  {COLOR_NAMES.get(color, color)}: {pct:.1f}%")

        basics = recommend_basics(analysis["pip_distribution"], deck.target_lands, land_count)
        if basics:
            click.echo(f"\nRecommended basics (targeting {deck.target_lands} total lands):")
            for land, count in sorted(basics.items(), key=lambda x: -x[1]):
                click.echo(f"  {land}: {count}")

        # Save per-deck analysis
        deck_output = os.path.join(output_dir, deck.name.lower())
        os.makedirs(deck_output, exist_ok=True)
        with open(os.path.join(deck_output, "analysis.json"), "w", encoding="utf-8") as f:
            json.dump(analysis, f, indent=2)

    # Save cross-deck analysis
    with open(os.path.join(output_dir, "mana-analysis.json"), "w", encoding="utf-8") as f:
        json.dump(all_analyses, f, indent=2)

    click.echo(f"\nDone: Analysis complete. Results saved to {output_dir}/")


# ── annotate ─────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--config", "config_path", default="decks.yaml", help="Path to decks.yaml.")
@click.option("--deck", "deck_name", default=None, help="Annotate a single deck by name.")
@click.option("--input-dir", default=None, help="Directory containing decklist files (default: same as config).")
def annotate(config_path: str, deck_name: str | None, input_dir: str | None):
    """Create annotated decklists with oracle text from Scryfall."""
    cfg = load_config(config_path)
    output_dir = os.path.join(cfg.config_dir, "output")
    if input_dir is None:
        input_dir = cfg.config_dir

    decks_to_process = cfg.decks
    if deck_name:
        decks_to_process = [d for d in cfg.decks if d.name.lower() == deck_name.lower()]
        if not decks_to_process:
            click.echo(f"Deck '{deck_name}' not found.")
            return

    all_dfc_lands: dict[str, list] = {}

    for deck in decks_to_process:
        # Look for a decklist file
        decklist_path = os.path.join(input_dir, deck.name.lower(), "decklist.txt")
        if not os.path.exists(decklist_path):
            # Also try the card_list as fallback
            decklist_path = os.path.join(input_dir, deck.name, "decklist_v1.txt")
        if not os.path.exists(decklist_path):
            click.echo(f"No decklist found for {deck.name} (looked for decklist.txt). Skipping.")
            continue

        click.echo(f"\n{'=' * 60}")
        click.echo(f"Annotating {deck.name} - {deck.commander}")
        click.echo(f"{'=' * 60}")

        cards = parse_decklist(decklist_path)
        click.echo(f"Found {len(cards)} card entries")

        # Fetch unique cards
        unique_names = list(dict.fromkeys(c["name"] for c in cards))
        click.echo(f"Fetching oracle text for {len(unique_names)} unique cards...")

        card_data_map = {}
        for i, name in enumerate(unique_names):
            click.echo(f"  [{i + 1}/{len(unique_names)}] {name[:50]}...", nl=False)
            data = fetch_card(name, full=True)
            card_data_map[name] = data
            dfc_tag = " [DFC]" if data.get("is_dfc") else ""
            status = f"OK{dfc_tag}" if data["found"] else "NOT FOUND"
            click.echo(f" {status}")

        # Build annotated output
        lines = [
            f"# {deck.name} - {deck.commander} - Annotated Decklist",
            "# Oracle text from Scryfall",
            "",
        ]

        current_section = None
        dfc_lands = []

        for card in cards:
            if card["section"] != current_section:
                current_section = card["section"]
                lines.extend(["", f"=== {current_section} ===", ""])

            data = card_data_map.get(card["name"], {})
            qty = card["quantity"]

            if data and data.get("found"):
                mana = data["mana_cost"] or "(no cost)"
                lines.append(f"{qty} {data['name']}")
                lines.append(f"   Mana: {mana} | Type: {data['type_line']}")

                if data.get("is_dfc") and data.get("card_faces"):
                    for j, face in enumerate(data["card_faces"]):
                        oracle = face.get("oracle_text", "").replace("\n", " / ")
                        face_mana = face.get("mana_cost", "")
                        lines.append(f"   --- Face {j + 1}: {face['name']} ---")
                        if face_mana:
                            lines.append(f"   Mana: {face_mana}")
                        lines.append(f"   Type: {face.get('type_line', '')}")
                        lines.append(f"   Oracle: {oracle[:200]}{'...' if len(oracle) > 200 else ''}")

                        # Track DFC lands
                        if j == 1 and "Land" in face.get("type_line", ""):
                            dfc_lands.append({
                                "front_name": data["card_faces"][0]["name"],
                                "back_name": face["name"],
                                "back_type": face.get("type_line", ""),
                                "back_oracle": oracle,
                                "section": current_section,
                            })
                else:
                    oracle = data.get("oracle_text", "").replace("\n", " / ")
                    lines.append(f"   Oracle: {oracle[:200]}{'...' if len(oracle) > 200 else ''}")

                lines.append("")
            else:
                lines.append(f"{qty} {card['name']}")
                lines.append("   *** NOT FOUND IN SCRYFALL ***")
                lines.append("")

        # DFC summary section
        if dfc_lands:
            lines.extend(["", "=" * 60, "DOUBLE-FACED CARDS WITH LAND BACKS", "=" * 60])
            for dfc in dfc_lands:
                lines.append(f"- {dfc['front_name']} // {dfc['back_name']}")
                lines.append(f"  Back type: {dfc['back_type']}")
                lines.append(f"  Back text: {dfc['back_oracle']}")

        all_dfc_lands[deck.name] = dfc_lands

        # Write output
        deck_output = os.path.join(output_dir, deck.name.lower())
        os.makedirs(deck_output, exist_ok=True)
        out_path = os.path.join(deck_output, "decklist-annotated.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        click.echo(f"\nAnnotated decklist: {out_path}")
        click.echo(f"DFC lands found: {len(dfc_lands)}")

    # Save DFC summary
    dfc_path = os.path.join(output_dir, "dfc-summary.json")
    os.makedirs(output_dir, exist_ok=True)
    with open(dfc_path, "w", encoding="utf-8") as f:
        json.dump(all_dfc_lands, f, indent=2)

    click.echo(f"\nDone: Annotation complete. DFC summary: {dfc_path}")


# ── export ───────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--config", "config_path", default="decks.yaml", help="Path to decks.yaml.")
@click.option("--format", "fmt", type=click.Choice(["moxfield", "archidekt"]), default="moxfield")
@click.option("--deck", "deck_name", default=None, help="Export a single deck by name.")
@click.option("--input-dir", default=None, help="Directory containing decklist files.")
def export(config_path: str, fmt: str, deck_name: str | None, input_dir: str | None):
    """Export decklists to Moxfield or Archidekt format."""
    cfg = load_config(config_path)
    output_dir = os.path.join(cfg.config_dir, "output")
    if input_dir is None:
        input_dir = cfg.config_dir

    decks_to_process = cfg.decks
    if deck_name:
        decks_to_process = [d for d in cfg.decks if d.name.lower() == deck_name.lower()]
        if not decks_to_process:
            click.echo(f"Deck '{deck_name}' not found.")
            return

    for deck in decks_to_process:
        decklist_path = os.path.join(input_dir, deck.name.lower(), "decklist.txt")
        if not os.path.exists(decklist_path):
            decklist_path = os.path.join(input_dir, deck.name, "decklist_v1.txt")
        if not os.path.exists(decklist_path):
            click.echo(f"No decklist found for {deck.name}. Skipping.")
            continue

        if fmt == "moxfield":
            text = export_moxfield(decklist_path, deck.commander, deck.partner)
            ext = "moxfield-export.txt"
        else:
            text = export_archidekt(decklist_path, deck.commander, deck.partner)
            ext = "archidekt-export.txt"

        deck_output = os.path.join(output_dir, deck.name.lower())
        os.makedirs(deck_output, exist_ok=True)
        out_path = os.path.join(deck_output, ext)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

        click.echo(f"Exported {deck.name} → {out_path}")

    click.echo(f"\nDone: Export complete ({fmt} format).")


# ── report ───────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--config", "config_path", default="decks.yaml", help="Path to decks.yaml.")
def report(config_path: str):
    """Generate a cross-deck analysis report."""
    cfg = load_config(config_path)
    output_dir = os.path.join(cfg.config_dir, "output")

    # Load existing analyses
    analyses = {}
    for deck in cfg.decks:
        analysis_path = os.path.join(output_dir, deck.name.lower(), "analysis.json")
        if os.path.exists(analysis_path):
            with open(analysis_path, "r", encoding="utf-8") as f:
                analyses[deck.name] = json.load(f)
        else:
            click.echo(f"No analysis found for {deck.name}. Run 'analyze' first.")

    # Load DFC data
    dfc_data = {}
    dfc_path = os.path.join(output_dir, "dfc-summary.json")
    if os.path.exists(dfc_path):
        with open(dfc_path, "r", encoding="utf-8") as f:
            dfc_data = json.load(f)

    report_text = generate_report(cfg, analyses, dfc_data, output_dir)
    click.echo(report_text)
    click.echo(f"\nDone: Report saved to {os.path.join(output_dir, 'report.md')}")


# ── suggest ──────────────────────────────────────────────────────────────────


@cli.command()
@click.option("--config", "config_path", default="decks.yaml", help="Path to decks.yaml.")
@click.argument("deck_name")
def suggest(config_path: str, deck_name: str):
    """AI-powered deck suggestions (requires ANTHROPIC_API_KEY)."""
    # Defer import so the CLI works without the anthropic package
    from mtg_commander.suggest import run_suggest

    cfg = load_config(config_path)
    deck = next((d for d in cfg.decks if d.name.lower() == deck_name.lower()), None)
    if not deck:
        click.echo(f"Deck '{deck_name}' not found. Available: {', '.join(d.name for d in cfg.decks)}")
        return

    run_suggest(cfg, deck)


if __name__ == "__main__":
    cli()
