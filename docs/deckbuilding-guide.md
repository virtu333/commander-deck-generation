# Commander Deck Building Guide

A reference guide for constructing balanced Commander/EDH decks at casual-to-mid power level.

---

## Quick Reference Table

| Category | Recommended Count | Notes |
|----------|-------------------|-------|
| **Lands** | 38-40 | Higher than conventional wisdom |
| **Ramp** | 5-8 | Less needed with proper land count |
| **Card Draw** | 10-12 | More if commander doesn't draw |
| **Single-Target Removal** | 4-6 | Less effective in multiplayer (free-rider problem) |
| **Board Wipes** | 3-5 | More valuable in multiplayer |
| **Creatures** | 20-30 | ~25 average; varies by strategy |
| **Win Conditions** | 7-10 | Cards that actually close games |

**Key Philosophy:** More lands, fewer mana rocks. Prefer green land ramp over artifacts.

---

## 1. Lands & Mana Sources

### Philosophy: Lands Over Rocks

**The average Commander deck is 3-5 lands short of where it should be.**

Many players compensate with mana rocks, but this is often a mistake:
- Rocks are vulnerable to removal (Vandalblast, Collector Ouphe, etc.)
- Rocks don't benefit from land-matters effects
- 2-3 CMC artifact ramp is particularly unappealing unless you have artifact synergies
- Lands are the most reliable mana sources in the game

**Exception:** Green-based land ramp (Rampant Growth, Cultivate, etc.) is excellent because it puts actual lands into play.

### Frank Karsten's Math for Commander

Based on Frank Karsten's probability analysis, converting 60-card math to 99-card decks:

**Conversion Formula:** `X × 99/60` where X = 60-card equivalent

| 60-card lands | Commander equivalent |
|---------------|---------------------|
| 24 lands | 40 lands |
| 25 lands | 41 lands |
| 26 lands | 43 lands |

**Commander.Land Formula:**
```
Lands = round(31.42 + (3.13 × avg CMC) − (0.28 × mana producers))
```

### Recommended Land Counts (Higher Than Conventional Wisdom)

| Deck Type | Land Count | Notes |
|-----------|------------|-------|
| Low curve (avg CMC < 2.5) | 36-38 | Can function on 3 lands |
| Mid curve (avg CMC 2.5-3.5) | 38-40 | Needs 4 lands reliably |
| High curve (avg CMC 3.5+) | 40-42 | Needs 5+ lands |
| Landfall/Land-matters | 42-45 | Lands are the strategy |

### Land Drop Probability (with 40 lands)

| Turn | Probability of hitting land drop |
|------|----------------------------------|
| 3 | 93.5% |
| 4 | 80% |
| 5 | ~65% |

With only 35 lands, you'll miss your 4th land drop in roughly 1 of 3 games.

### Color Count Adjustments

| Colors | Base | Reasoning |
|--------|------|-----------|
| Mono | 36-38 | No color fixing needed |
| 2-color | 37-39 | Some duals required |
| 3-color | 38-40 | Significant fixing needed |
| 4-color | 39-41 | Heavy fixing requirement |
| 5-color | 40-42 | Maximum fixing |

---

## 2. Color Sources & Mana Base

### Frank Karsten's Colored Source Requirements

Based on Karsten's probability tables (targeting ~90% consistency):

**For 60-card decks (scale up for Commander):**

| Mana Cost | Turn to Cast | Sources Needed (60-card) | Commander Equivalent |
|-----------|--------------|--------------------------|---------------------|
| 1C (single pip) | Turn 1 | 13 | ~22 |
| 1C | Turn 2 | 12 | ~20 |
| 1C | Turn 3 | 10 | ~17 |
| 1C | Turn 4 | 8-9 | ~14-15 |
| CC (double pip) | Turn 2 | 19 | ~32 |
| CC | Turn 3 | 16 | ~27 |
| CC | Turn 4 | 14 | ~23 |
| CCC (triple pip) | Turn 3 | 22 | ~37 |
| CCC | Turn 4 | 18 | ~30 |

**Key Insight:** Triple-pip costs (like Goblin Chainwhirler's RRR) need ~37 red sources to cast on turn 3 - easy in mono-red, nearly impossible in 3-color.

### The Pip Counting Method

1. Count all colored mana symbols (pips) in your deck
2. Calculate percentage for each color
3. Ensure your lands produce mana in roughly those proportions

**Example for Bant (WUG) deck:**
- White pips: 45 (28%)
- Blue pips: 66 (41%)
- Green pips: 50 (31%)
- → Your mana base should produce ~28% W, ~41% U, ~31% G

### Color Source Minimums (Commander - 99 cards)

| Pip Requirement | Sources Needed | Notes |
|-----------------|----------------|-------|
| Single pip (1W) | 17-20 sources | For turn 2-3 plays |
| Double pip (WW) | 23-27 sources | For turn 3-4 plays |
| Triple pip (WWW) | 30-37 sources | Very demanding - avoid in multicolor |

### Recommended Dual Lands by Budget

**Budget-Friendly (under $5):**
- Pain lands (e.g., Adarkar Wastes)
- Check lands (e.g., Glacial Fortress)
- Pathway lands
- Temples/Scry lands
- Vivid lands
- Tri-lands (enters tapped)

**Mid-Budget ($5-15):**
- Filter lands
- Battle lands
- Creature lands
- Horizon lands

**Premium:**
- Shock lands (highly recommended for green decks - fetchable)
- Fetch lands
- Original dual lands

### Three-Color Mana Base Template (36 lands)

```
9-10 Dual lands (mix of types you own)
3-4 Tri-lands or Command Tower effects
10-12 Basics (distributed by pip count)
5-7 Utility lands
3-4 Fetch lands (if budget allows)
```

---

## 3. Ramp Package (5-10 cards, strategy dependent)

### Philosophy: Quality Over Quantity

**If you're running enough lands (38-40+), you need less ramp.**

The conventional wisdom of "10-13 ramp cards" assumes an underpowered mana base. With proper land counts, you can be more selective about ramp and run only the best options.

### Ramp Hierarchy (Best to Worst)

**Tier 1 - Land Ramp (Green) - EXCELLENT:**
Puts actual lands into play. Resilient, benefits from land synergies.
- Rampant Growth, Farseek, Nature's Lore (2 CMC)
- Three Visits (2 CMC, fetches untapped)
- Cultivate, Kodama's Reach (3 CMC, card advantage)
- Skyshroud Claim (4 CMC, two untapped forests)

**Tier 2 - Sol Ring - STAPLE:**
- Sol Ring is still Sol Ring. Play it.

**Tier 3 - 1 CMC Dorks (Green) - GOOD:**
Fast but fragile. Better in lower-curve decks.
- Llanowar Elves, Elvish Mystic, Fyndhorn Elves
- Birds of Paradise (color fixing)

**Tier 4 - 2-3 CMC Mana Rocks - SITUATIONAL:**
Only if your deck has artifact synergies or no access to green.
- Arcane Signet (best of the bunch - 2 CMC, any color)
- Talismans (2 CMC, flexible)
- Signets (2 CMC, require mana input)
- Mind Stone (2 CMC, can cycle)

**Tier 5 - 3+ CMC Rocks - AVOID:**
Too slow unless they do something else (e.g., Chromatic Lantern for fixing).

### Recommended Ramp by Deck Type

| Deck Type | Ramp Cards | Notes |
|-----------|------------|-------|
| Green deck (38+ lands) | 5-8 | Land ramp + Sol Ring |
| Non-green deck (38+ lands) | 5-7 | Sol Ring + best rocks only |
| Artifact synergy deck | 8-12 | Rocks serve double duty |
| High curve (40+ lands) | 6-10 | More lands = less ramp needed |

### Non-Green Alternatives
When you can't use land ramp:
- Sword of the Animist (equipment that ramps)
- Wayfarer's Bauble (land to hand)
- Burnished Hart (expensive but puts lands in play)
- Solemn Simulacrum (land + card on death)

---

## 4. Card Draw (10-12 cards)

### Card Draw Guidelines
- Minimum 10 card draw/advantage sources
- Can reduce if commander draws cards
- Prioritize repeatable draw over one-shots

### Types of Card Draw

**Repeatable Engines:**
- Phyrexian Arena, Rhystic Study
- Sylvan Library, Mystic Remora
- Beast Whisperer, Guardian Project (creature decks)

**Burst Draw:**
- Blue Sun's Zenith, Pull from Tomorrow
- Read the Bones, Sign in Blood
- Harmonize, Rishkar's Expertise

**Conditional/Cantrips:**
- Brainstorm, Ponder, Preordain (Blue)
- Night's Whisper, Village Rites (Black)
- Cathartic Reunion, Faithless Looting (Red)

### Commander as Card Draw
If your commander draws cards, you can reduce dedicated draw slots:
- Commander draws reliably: 7-9 draw spells
- Commander draws conditionally: 9-11 draw spells
- Commander doesn't draw: 10-12+ draw spells

---

## 5. Removal & Interaction (8-12 cards)

### The Multiplayer Removal Problem

**Single-target removal has a free-rider problem in 4-player games.**

When you remove someone's threat:
- You spend a card (-1 for you)
- All 3 opponents benefit equally
- You bear 100% of the cost, receive 33% of the benefit
- The two players who didn't act are now up a card on you

This shifts priorities:
1. **Board wipes** - Everyone pays, playing field reset
2. **Proactive threats** - Advance your plan instead of policing others
3. **Removal with upside** - Cards that remove AND give you value
4. **Counterspells** - At least you're protecting yourself specifically
5. **Targeted removal** - Still needed, but fewer than conventional wisdom suggests

### Recommended Breakdown

| Type | Count | Notes |
|------|-------|---------|
| Board wipes | 3-5 | Primary removal, scales in multiplayer |
| Single-target removal | 4-6 | Lower than conventional; keep the best |
| Counterspells (Blue) | 2-4 | Protects your stuff specifically |
| Graveyard hate | 1-2 | Meta dependent |

### Single-Target Removal by Color

**White:**
- Swords to Plowshares, Path to Exile (creatures)
- Generous Gift, Council's Judgment (any permanent)

**Blue:**
- Reality Shift, Pongify/Rapid Hybridization (creatures)
- Counterspells (prevention)
- Cyclonic Rift (bounce)

**Black:**
- Go for the Throat, Infernal Grasp (creatures)
- Feed the Swarm (enchantments too)
- Deadly Rollick (free removal)

**Red:**
- Chaos Warp (any permanent)
- Abrade, Vandalblast (artifacts)
- Blasphemous Act (borderline wipe)

**Green:**
- Beast Within (any permanent)
- Krosan Grip, Nature's Claim (artifacts/enchantments)
- Ram Through (creature fight)

### Board Wipes by Color

**White:** Wrath of God, Day of Judgment, Farewell, Austere Command
**Blue:** Cyclonic Rift, Flood of Tears
**Black:** Damnation, Toxic Deluge, Crux of Fate
**Red:** Blasphemous Act, Chain Reaction, Vanquish the Horde
**Green:** Ezuri's Predation, Bane of Progress (artifacts/enchantments)

### Removal Count by Strategy
- Aggro/Proactive: 6-8 total (fewer wipes, be the threat)
- Midrange: 8-10 total (balanced)
- Control: 10-14 total (more wipes)

### Removal That Provides Value (Preferred)

These feel less bad to cast because you get something beyond just answering a threat:

**Creatures with removal ETBs:**
- Ravenous Chupacabra, Shriekmaw, Meteor Golem
- Reclamation Sage, Acidic Slime
- Duplicant, Noxious Gearhulk

**Removal + Card Advantage:**
- Binding the Old Gods (removal + ramp + deathtouch)
- Inscription of Ruin (modal, can draw)
- Curtains' Call (2-for-1 at instant speed)

**Removal that advances your plan:**
- Ravenous Pursuit (removal + creature)
- Eaten Alive (sac outlet + exile)
- Dreadbore-type effects in reanimator (fills your yard)

---

## 6. Creatures (20-30 cards)

### Creature Count by Strategy

| Strategy | Creature Count |
|----------|----------------|
| Creature-based aggro | 30-40 |
| Tribal | 30-35 |
| Midrange/Value | 25-30 |
| Spellslinger | 10-20 |
| Control | 10-15 |
| Combo | 15-25 |

### Creature Roles to Include
1. **Utility creatures** - Removal, card draw, ramp on a body
2. **Value engines** - Repeatable effects
3. **Synergy pieces** - Work with commander/theme
4. **Finishers** - Can close out games
5. **Protection** - Protect your board/commander

---

## 7. Win Conditions (7-10 cards)

### Every Deck Needs Ways to Win
- Don't assume you'll "figure it out"
- Include dedicated cards that end games
- Mix of primary and backup win conditions

### Types of Win Conditions

**Combat-Based:**
- Big creatures with evasion
- Going wide with tokens
- Voltron commander damage
- Extra combat steps

**Combo-Based:**
- Infinite damage/mill
- Infinite tokens
- Infinite mana + outlet

**Value/Attrition:**
- Overwhelming card advantage
- Resource denial
- Gradual life drain

---

## 8. The 8x8 Theory

A popular framework for building consistent decks:

### Structure
- 1 Commander
- 35 Lands
- 8 Categories × 8 Cards = 64 spells

### Core Four Categories (Always Include)
1. **Ramp** - Mana acceleration
2. **Card Draw** - Card advantage
3. **Removal** - Answers to threats
4. **Protection** - Protecting your gameplan

### Four Flex Categories (Deck-Dependent)
Choose based on your commander/strategy:
- Creatures
- Synergy pieces
- Recursion
- Tutors
- Win conditions
- Tribal support
- +1/+1 counters
- Tokens
- etc.

### Important Notes
- 8x8 is a starting framework, not a rigid rule
- Adjust after testing (some categories may need 6, others 10)
- Ensures baseline consistency

---

## 9. Deck Analysis Checklist

When reviewing a deck, check:

- [ ] **Land count appropriate for curve?** (38-40 baseline)
- [ ] **Enough colored sources for pip-heavy spells?** (use Karsten tables)
- [ ] **Ramp package efficient?** (5-8 cards, prefer land ramp)
- [ ] **10+ card draw sources?**
- [ ] **3-5 board wipes?** (primary removal in multiplayer)
- [ ] **4-6 targeted removal?** (fewer than conventional wisdom)
- [ ] **Clear win conditions identified?** (7-10 cards)
- [ ] **Mana curve reasonable?** (peak at 2-4 CMC)
- [ ] **Average CMC under 3.5?**
- [ ] **Enough creatures for strategy?**
- [ ] **Mana rocks justified?** (artifact synergy or no green access)

---

## 10. Power Level Considerations (Casual-to-Mid)

For the wedding party decks targeting casual-to-mid power:

### Avoid
- Fast mana (Mana Crypt, Mana Vault, Chrome Mox)
- Instant-win combos before turn 8
- Excessive tutors (1-3 is fine)
- Mass land destruction
- Heavy stax/resource denial

### Include
- Interaction that doesn't feel oppressive
- Win conditions that take a few turns to set up
- Splashy, memorable plays
- Cards that match the deck's personality/theme

---

## Sources

### Primary References
- [Frank Karsten - How Many Sources Do You Need to Consistently Cast Your Spells (2022 Update)](https://www.tcgplayer.com/content/article/How-Many-Sources-Do-You-Need-to-Consistently-Cast-Your-Spells-A-2022-Update/dc23a7d2-0a16-4c0b-ad36-586fcca03ad8/)
- [Commander.Land - Mana Base Calculator](https://commander.land/about.html) (built on Karsten's math)
- [GitHub - Expanded Mana Base Guide](https://gist.github.com/teryror/881d60e08480a56043895d3bbb83c374)

### Additional Resources
- [EDHREC - Commander Mana Curves for Beginners](https://edhrec.com/articles/commander-mana-curves-for-beginners)
- [EDHREC - Superior Numbers: Land Counts](https://edhrec.com/articles/superior-numbers-land-counts)
- [Draftsim - How Many Lands Should You Really Play in Commander?](https://draftsim.com/mtg-edh-deck-number-of-lands/)
- [Draftsim - How Much Removal Should You Really Play in Commander?](https://draftsim.com/edh-how-much-removal/)
- [Draftsim - How Much Card Draw Should You Really Play in Commander?](https://draftsim.com/edh-how-much-card-draw/)
- [Draftsim - Here's the Right Number of Creatures](https://draftsim.com/how-many-creatures-in-a-commander-deck/)
- [Cool Stuff Inc - Commander Mana Bases](https://www.coolstuffinc.com/a/markwischkaemper-07262022-commander-mana-bases-how-many-lands-should-you-run)
- [The 8x8 Theory for EDH](https://the8x8theory.tumblr.com/what-is-the-8x8-theory)
- [Brainstorm Brewery - Unified Theory of Commander: Mana](https://brainstormbrewery.com/unified-theory-of-commander-mana/)
- [Card Kingdom - 30 Essential Removal Spells](https://blog.cardkingdom.com/30-essential-removal-spells-for-commander/)
- [Cardsphere - Building a Commander Deck: Structure](https://blog.cardsphere.com/building-a-commander-deck-part-two-structure/)
