# MTG Commander Deck Builder

A config-driven CLI for building personalized Magic: The Gathering Commander decks. Define your group, assign commanders and themes, input card lists, and get automated mana analysis, annotated decklists, and platform exports.

Built for wedding parties, friend groups, or anyone building multiple themed Commander decks at once.

## Quick Start

```bash
# Clone the repo
git clone https://github.com/virtu333/commander-deck-generation.git
cd commander-deck-generation

# Install
pip install -e .

# Create a new project
mtg-commander init

# Or run the included example
mtg-commander analyze --config example/decks.yaml
```

## Commands

### `mtg-commander init`
Scaffold a new project with interactive prompts. Creates a `decks.yaml` config and empty card list files.

```bash
mtg-commander init --dir my-decks
```

### `mtg-commander analyze`
Run mana analysis on all decks. Fetches card data from Scryfall, counts color pips, and recommends basic land counts using [Frank Karsten's methodology](docs/deckbuilding-guide.md).

```bash
mtg-commander analyze --config decks.yaml
mtg-commander analyze --config decks.yaml --deck Player1
```

### `mtg-commander annotate`
Create annotated decklists with oracle text from Scryfall. Identifies double-faced cards with land backs for mana counting.

```bash
mtg-commander annotate --config decks.yaml
```

### `mtg-commander export`
Export decklists to Moxfield or Archidekt format for import into those platforms.

```bash
mtg-commander export --config decks.yaml --format moxfield
mtg-commander export --config decks.yaml --format archidekt --deck Player2
```

### `mtg-commander report`
Generate a cross-deck analysis report in markdown. Requires `analyze` to have been run first.

```bash
mtg-commander report --config decks.yaml
```

### `mtg-commander suggest` (optional AI)
Get AI-powered deck improvement suggestions. Requires an Anthropic API key.

```bash
export ANTHROPIC_API_KEY=sk-ant-...
pip install 'mtg-commander[ai]'
mtg-commander suggest Player1 --config decks.yaml
```

## Configuration

All project settings live in a single `decks.yaml` file:

```yaml
project:
  name: "My Commander Decks"
  budget_limit: 5.00
  power_level: "casual-to-mid"

defaults:
  target_lands: 38

decks:
  - name: "Player1"
    commander: "Commander Name"
    colors: [W, U, G]
    theme: "Deck theme"
    personality: "Who is this for?"
    card_list: "player1/cards.txt"
```

See `templates/decks.yaml` for a starter config and `templates/cards-example.txt` for the card list format.

## Card List Format

One card per line, organized by section headers:

```
=== COMMANDER ===
Galadriel, Light of Valinor

=== CREATURES ===
Solemn Simulacrum
Mulldrifter

=== INSTANTS ===
Swords to Plowshares

=== LANDS ===
Command Tower
```

## How It Works

1. **Define** your group in `decks.yaml` (names, commanders, themes, colors)
2. **List** cards in each person's card list file
3. **Analyze** to get mana pip distribution and basic land recommendations
4. **Refine** your deck (manually, or use `suggest` for AI assistance)
5. **Export** to Moxfield or Archidekt to manage online

The tool uses the [Scryfall API](https://scryfall.com/docs/api) (free, no auth required) and caches results locally so repeated runs are fast.

## Project Structure

```
your-project/
├── decks.yaml              # Your config
├── player1/cards.txt       # Card lists (one per deck)
├── player2/cards.txt
└── output/                 # Generated analysis, exports, reports
```

## Requirements

- Python 3.10+
- Internet connection (for Scryfall API, first run only — results are cached)

## Credits

- Mana analysis methodology: [Frank Karsten](https://strategy.channelfireball.com/all-strategy/home/how-many-lands-do-you-need-to-consistently-hit-your-land-drops/)
- Card data: [Scryfall API](https://scryfall.com/docs/api)
- AI suggestions: [Anthropic Claude](https://www.anthropic.com/) (optional)
