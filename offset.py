"""Standalone script to view your cumulative carbon footprint and get offset donation suggestions."""

from __future__ import annotations

import json
import os

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "impact_history.json")

# Offset constants
CO2_PER_TREE_GRAMS = 22_000  # One tree offsets ~22kg CO2/year
COST_PER_TREE = 0.50         # ~$0.50 per tree on Tree Nation
COST_PER_KG_PLASTIC = 1.00   # ~$1 per kg plastic removed (The Ocean Cleanup)

TREE_NATION_URL = "https://tree-nation.com/plant-trees"
OCEAN_CLEANUP_URL = "https://theoceancleanup.com/donate/"


def load_history() -> dict | None:
    """Load impact history from disk. Returns None if no file exists."""
    if not os.path.exists(HISTORY_FILE):
        return None
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)


def main():
    history = load_history()

    if history is None or history.get("total_runs", 0) == 0:
        print("\n  No emission data yet. Run the agent first to generate impact history.")
        print(f"  History file: {HISTORY_FILE}")
        return

    total_runs = history["total_runs"]
    total_tokens = history["total_tokens"]
    total_co2_g = history["total_co2_grams"]
    total_co2_kg = total_co2_g / 1000
    total_water_ml = history.get("total_water_ml", 0.0)
    total_water_l = total_water_ml / 1000

    # --- Footprint summary ---
    print(f"\n{'='*55}")
    print("  ENVIRONMENTAL FOOTPRINT SUMMARY")
    print(f"{'='*55}")
    print(f"  Total runs:    {total_runs}")
    print(f"  Total tokens:  {total_tokens}")
    print(f"  Total CO2:     {total_co2_g}g ({round(total_co2_kg, 4)}kg)")
    print(f"  Total water:   {total_water_ml}mL ({round(total_water_l, 4)}L)")
    glasses = total_water_ml / 250.0
    print(f"    ~ equivalent to {round(glasses, 2)} glasses of water")

    # Tree threshold progress
    trees_equivalent = total_co2_g / CO2_PER_TREE_GRAMS
    progress_pct = (total_co2_g % CO2_PER_TREE_GRAMS) / CO2_PER_TREE_GRAMS * 100
    full_trees = int(trees_equivalent)

    print(f"\n  Tree equivalence:")
    print(f"    {round(trees_equivalent, 4)} trees needed to offset your emissions")
    if full_trees > 0:
        print(f"    {full_trees} full tree(s) worth of CO2 emitted")
    print(f"    Progress toward next tree: {round(progress_pct, 1)}% of 22kg")

    # --- Donation suggestions ---
    trees_needed = max(1, round(trees_equivalent + 0.5))  # round up, minimum 1
    tree_cost = round(trees_needed * COST_PER_TREE, 2)
    ocean_cost = round(total_co2_kg * COST_PER_KG_PLASTIC, 2)

    print(f"\n{'='*55}")
    print("  OFFSET YOUR EMISSIONS")
    print(f"{'='*55}")

    print(f"\n  Tree Nation (plant trees to absorb CO2):")
    print(f"    Plant {trees_needed} tree(s) for ~${tree_cost}")
    print(f"    {TREE_NATION_URL}")

    print(f"\n  The Ocean Cleanup (remove plastic from oceans):")
    print(f"    Remove ~{round(total_co2_kg, 2)}kg of plastic for ~${max(ocean_cost, 1.00)}")
    print(f"    {OCEAN_CLEANUP_URL}")

    print(f"\n{'='*55}")
    print("  Every small action helps. Thank you for caring!")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    main()
