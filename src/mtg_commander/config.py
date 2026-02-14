"""Load and validate decks.yaml configuration."""

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml


VALID_COLORS = {"W", "U", "B", "R", "G"}


@dataclass
class DeckConfig:
    name: str
    commander: str
    colors: list[str]
    card_list: str  # path relative to config file
    partner: str | None = None
    theme: str | None = None
    personality: str | None = None
    target_lands: int = 38


@dataclass
class ProjectConfig:
    name: str
    decks: list[DeckConfig]
    description: str = ""
    budget_limit: float | None = None
    power_level: str = "casual-to-mid"
    default_target_lands: int = 38
    config_dir: str = ""  # directory containing decks.yaml, for resolving relative paths


def load_config(config_path: str) -> ProjectConfig:
    """Load and validate a decks.yaml file."""
    config_path = os.path.abspath(config_path)
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)

    if not raw or not isinstance(raw, dict):
        raise ValueError("Config file is empty or not valid YAML")

    project = raw.get("project", {})
    defaults = raw.get("defaults", {})
    raw_decks = raw.get("decks", [])

    if not raw_decks:
        raise ValueError("Config must define at least one deck under 'decks:'")

    config_dir = os.path.dirname(config_path)
    default_lands = defaults.get("target_lands", 38)

    decks = []
    for i, d in enumerate(raw_decks):
        name = d.get("name")
        commander = d.get("commander")
        colors = d.get("colors", [])
        card_list = d.get("card_list")

        if not name:
            raise ValueError(f"Deck {i + 1} is missing 'name'")
        if not commander:
            raise ValueError(f"Deck '{name}' is missing 'commander'")
        if not card_list:
            raise ValueError(f"Deck '{name}' is missing 'card_list'")

        # Validate colors
        for c in colors:
            if c not in VALID_COLORS:
                raise ValueError(f"Deck '{name}' has invalid color '{c}'. Use: {VALID_COLORS}")

        # Resolve card_list path relative to config directory
        resolved_path = os.path.join(config_dir, card_list)
        if not os.path.exists(resolved_path):
            raise FileNotFoundError(f"Card list not found for '{name}': {resolved_path}")

        decks.append(DeckConfig(
            name=name,
            commander=commander,
            partner=d.get("partner"),
            colors=colors,
            theme=d.get("theme"),
            personality=d.get("personality"),
            card_list=resolved_path,
            target_lands=d.get("target_lands", default_lands),
        ))

    return ProjectConfig(
        name=project.get("name", "Commander Decks"),
        description=project.get("description", ""),
        budget_limit=project.get("budget_limit"),
        power_level=project.get("power_level", "casual-to-mid"),
        default_target_lands=default_lands,
        decks=decks,
        config_dir=config_dir,
    )
