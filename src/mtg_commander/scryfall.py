"""Scryfall API client with rate limiting and disk caching."""

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

CACHE_DIR = os.path.join(os.getcwd(), ".cache", "scryfall")
API_BASE = "https://api.scryfall.com/cards/named"
RATE_LIMIT_SECONDS = 0.1

_last_request_time = 0.0


def _clean_card_name(name: str) -> str:
    """Strip annotations, quantities, and comments from a card name."""
    clean = name.strip()
    clean = re.sub(r"\s*\[[^\]]*\]\s*", "", clean)  # [ADD], [CUT], etc.
    clean = re.sub(r"\s*\([^)]*\)\s*", "", clean)    # (Custom), (duplicate), etc.
    clean = re.sub(r"\s*x\d+\s*$", "", clean)        # x2, x3 trailing

    # Handle "// comment" vs DFC names like "Front // Back"
    if "//" in clean and not clean.startswith("//"):
        parts = clean.split("//")
        if not (len(parts[0].strip()) > 2 and len(parts[1].strip()) > 2):
            clean = parts[0].strip()

    return clean


def _cache_key(name: str) -> str:
    """Produce a filesystem-safe cache key from a card name."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug[:80]  # cap length for filesystem safety


def _rate_limit() -> None:
    """Enforce minimum delay between Scryfall API requests."""
    global _last_request_time
    elapsed = time.time() - _last_request_time
    if elapsed < RATE_LIMIT_SECONDS:
        time.sleep(RATE_LIMIT_SECONDS - elapsed)
    _last_request_time = time.time()


def fetch_card(card_name: str, full: bool = False) -> dict:
    """Fetch card data from Scryfall. Uses disk cache to avoid repeated API calls.

    Args:
        card_name: Raw card name (annotations will be stripped).
        full: If True, include oracle text and DFC face data.

    Returns:
        Dict with card data. Always includes 'name' and 'found' keys.
    """
    clean_name = _clean_card_name(card_name)
    if len(clean_name) < 2:
        return {"name": card_name, "found": False, "error": "Name too short"}

    # Check disk cache
    cache_suffix = "-full" if full else ""
    cache_path = os.path.join(CACHE_DIR, f"{_cache_key(clean_name)}{cache_suffix}.json")
    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Fetch from API
    _rate_limit()
    encoded = urllib.parse.quote(clean_name)
    url = f"{API_BASE}?fuzzy={encoded}"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MTGCommanderCLI/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        error = "Not found" if e.code == 404 else str(e)
        return {"name": clean_name, "found": False, "error": error}
    except Exception as e:
        return {"name": clean_name, "found": False, "error": str(e)}

    result = {
        "name": data.get("name", clean_name),
        "mana_cost": data.get("mana_cost", ""),
        "cmc": data.get("cmc", 0),
        "type_line": data.get("type_line", ""),
        "colors": data.get("colors", []),
        "color_identity": data.get("color_identity", []),
        "layout": data.get("layout", "normal"),
        "found": True,
    }

    if full:
        result["oracle_text"] = data.get("oracle_text", "")
        result["is_dfc"] = "card_faces" in data
        if "card_faces" in data:
            result["card_faces"] = [
                {
                    "name": face.get("name", ""),
                    "mana_cost": face.get("mana_cost", ""),
                    "type_line": face.get("type_line", ""),
                    "oracle_text": face.get("oracle_text", ""),
                }
                for face in data["card_faces"]
            ]
            # Use front face oracle text if main is empty
            if not result["oracle_text"] and result["card_faces"]:
                result["oracle_text"] = result["card_faces"][0].get("oracle_text", "")
        else:
            result["card_faces"] = []

    # Write to cache
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result
