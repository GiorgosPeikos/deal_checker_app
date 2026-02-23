# Vintage Agora Deal Checker

A small Kivy app I built for my hobby retail workflow. It helps me decide, in a few seconds, whether a flea market deal is likely to be profitable for eBay resale.

The app focuses on fast inputs, a clear “BUY or SKIP” recommendation, and a practical budget tracker for a day at the market.

---

## What problem it solves

When you are buying items in person, you often need an immediate answer to:

- How much profit could I make after eBay fees and shipping costs?
- What is the maximum price I should pay to keep a minimum profit?
- How much budget do I have left today if I keep buying deals?

This app provides those answers with minimal friction.

---

## Features

- **Deal evaluation**
  - Computes expected profit after fees and costs
  - Suggests a **maximum buy price** to reach a minimum target profit
  - Outputs a simple recommendation: **BUY** or **SKIP**

- **Day budget tracking**
  - Set a daily budget before the market
  - Press “Bought it” after each purchase to update remaining budget and spent amount

- **Fast entry UI**
  - Numeric fields with default values
  - Clears defaults on focus and restores them if left empty

---

## How the deal calculation works

Given these inputs:

- Buy price (what you pay at the market)
- Resell price (item price on eBay)
- Shipping charged (what the buyer pays for shipping)
- Shipping cost (your shipping cost)
- Packaging cost
- Target profit (internal threshold)

The app computes:

- **Total charged to buyer**: `G = sell_price + ship_charged`
- **eBay fee**: calculated from `G` using the formula implemented in `dealchecker/core/fees.py`
- **Profit**:
  - `profit = G - fee - buy_price - ship_cost - packaging`
- **Maximum buy price** for the target profit:
  - `max_buy = G - fee - ship_cost - packaging - target_profit`
- **Decision**:
  - `BUY` if `buy_price <= max_buy`, otherwise `SKIP`

### Current UI assumptions

- The UI uses a single “Shipping” field and currently sets:
  - `ship_charged == ship_cost`
- The BUY or SKIP decision uses an internal minimum profit threshold:
  - `DECISION_MIN_PROFIT_EUR = 5.0`

You can change both behaviors in `dealchecker/ui/app.py`.

---

## Project structure

- `main.py`  
  Entry point that runs the Kivy application.

- `dealchecker/core/`  
  Core logic (no UI):
  - `calc.py` deal evaluation
  - `fees.py` eBay fee calculation utilities
  - `model.py` dataclasses for inputs and outputs

- `dealchecker/ui/`  
  Kivy UI:
  - `app.py` screens, widgets, and UI logic (KV string embedded)

- `assets/`  
  App assets (logo).

- `tests/`  
  Unit tests for calculation logic.

---

## Run locally (desktop)

### Requirements

- Python 3.10+
- Kivy

### Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install kivy
```

Run the app:

```bash
python main.py
```

---

## Run tests

```bash
pip install pytest
pytest -q
```

---

## Build for Android (Buildozer)

A `buildozer.spec` is included.

Typical flow (Linux environment recommended):

```bash
pip install buildozer
buildozer -v android debug
```

This will produce an APK you can install on a device for testing.

Notes:
- Android builds require additional system dependencies (SDK, NDK, Java).
- The `buildozer.spec` already declares `requirements = python3,kivy`.

---

## Roadmap ideas (optional)

- Separate fields for “shipping charged” vs “shipping cost”
- Support multiple marketplaces and fee models
- Persist daily budget state between sessions
- Add a history list of scanned deals
- Add “categories” (media, toys, porcelain, electronics) with typical shipping presets

---

## Disclaimer

This tool provides a quick estimate, not an accounting guarantee. Real profit depends on actual fees, shipping labels, packaging, returns, and market variability. Always verify assumptions for your specific eBay settings and category fee rules. It is made for fun, to support one of my hobbies.

---
