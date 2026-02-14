"""Optional AI-powered deck suggestions using Claude API."""

import json
import os

import click

from mtg_commander.config import ProjectConfig, DeckConfig
from mtg_commander.parser import parse_card_list


GUIDE_EXCERPT = """
Key deckbuilding principles (Frank Karsten methodology adapted for Commander):
- Target 38-40 lands for 3-color decks, 39-41 for 4-color
- Land ramp (Cultivate, Kodama's Reach) preferred over mana rocks
- 3-5 board wipes, 4-6 targeted removal, 2-4 counterspells
- 10+ card draw/advantage sources (fewer if commander generates value)
- 7-10 dedicated win condition cards
- Casual-to-mid power level: avoid fast mana, infinite combos, excessive tutors
"""


def run_suggest(config: ProjectConfig, deck: DeckConfig) -> None:
    """Run AI-powered suggestions for a single deck."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not api_key:
        click.echo("No ANTHROPIC_API_KEY found in environment.\n")
        click.echo("To use AI suggestions, set your API key:")
        click.echo("  export ANTHROPIC_API_KEY=sk-ant-...")
        click.echo("\nFor manual review, see docs/deckbuilding-guide.md")
        return

    try:
        import anthropic
    except ImportError:
        click.echo("The 'anthropic' package is not installed.")
        click.echo("Install it with: pip install 'mtg-commander[ai]'")
        return

    # Load card list
    cards = parse_card_list(deck.card_list)
    all_cards = []
    for section, names in cards.items():
        for name in names:
            all_cards.append(f"[{section}] {name}")

    card_list_text = "\n".join(all_cards)

    # Load analysis if available
    analysis_text = ""
    analysis_path = os.path.join(config.config_dir, "output", deck.name.lower(), "analysis.json")
    if os.path.exists(analysis_path):
        with open(analysis_path, "r", encoding="utf-8") as f:
            analysis = json.load(f)
        analysis_text = f"""
Mana Analysis:
- Average CMC: {analysis.get('avg_cmc', 'unknown')}
- Pip distribution: {json.dumps(analysis.get('pip_distribution', {}), indent=2)}
- Cards not found: {analysis.get('not_found', [])}
"""

    budget_note = ""
    if config.budget_limit:
        budget_note = f"Budget constraint: additions should be under ${config.budget_limit:.2f} per card."

    prompt = f"""You are an experienced Magic: The Gathering Commander deckbuilder.

Review this deck and suggest improvements. Be specific with card names and reasoning.

**Deck:** {deck.name} — {deck.commander}
{"**Partner:** " + deck.partner if deck.partner else ""}
**Colors:** {', '.join(deck.colors)}
**Theme:** {deck.theme or 'Not specified'}
**Personality:** {deck.personality or 'Not specified'}
**Power Level:** {config.power_level}
{budget_note}

{GUIDE_EXCERPT}

**Current Card List:**
{card_list_text}

{analysis_text}

Please provide:
1. **Suggested Cuts** (5-10 cards): weakest or off-theme cards, with brief reasoning for each
2. **Suggested Adds** (5-10 cards): budget-friendly, theme-fitting replacements, with brief reasoning
3. **Mana Base Notes**: any land adjustments needed
4. **Overall Assessment**: 2-3 sentences on the deck's strengths and areas for improvement
"""

    click.echo(f"Sending {deck.name}'s deck to Claude for analysis...")
    click.echo("(This may take 10-20 seconds)\n")

    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

    result = response.content[0].text

    click.echo(result)

    # Save to file
    output_dir = os.path.join(config.config_dir, "output", deck.name.lower())
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "suggestions.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"# AI Suggestions for {deck.name} — {deck.commander}\n\n")
        f.write(result)

    click.echo(f"\n✅ Suggestions saved to {out_path}")
