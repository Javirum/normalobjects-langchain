import json
import os
from datetime import datetime

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "impact_history.json")


class EnvironmentalImpactCalculator:
    """Calculate the environmental impact of LLM API calls with persistent tracking."""

    # Tree offset threshold: one tree absorbs ~22kg CO2/year
    CO2_TREE_THRESHOLD = 22_000  # grams

    # Estimated grams of CO2 per 1,000 tokens for different models
    CO2_PER_1K_TOKENS = {
        "gpt-4o-mini": 0.4,
        "gpt-4o": 1.0,
        "gpt-4": 1.5,
        "gpt-3.5-turbo": 0.2,
    }

    # Estimated mL of water per 1,000 tokens (data center cooling)
    # Based on Li et al., "Making AI Less Thirsty"
    WATER_ML_PER_1K_TOKENS = {
        "gpt-4o-mini": 0.25,
        "gpt-4o": 0.50,
        "gpt-4": 0.75,
        "gpt-3.5-turbo": 0.15,
    }

    # Reference values for equivalency comparisons
    CO2_PER_METER_DRIVEN = 0.21        # avg car ~0.21g CO2/meter
    CO2_PER_GOOGLE_SEARCH = 0.2        # ~0.2g CO2 per Google search
    CO2_PER_EMAIL = 4.0                # ~4g CO2 per email
    CO2_PER_SMARTPHONE_CHARGE = 8.0    # ~8g CO2 per full phone charge

    # Water reference values (mL)
    WATER_PER_GLASS = 250.0            # ~250 mL per glass
    WATER_PER_TOILET_FLUSH = 6_000.0   # ~6,000 mL per flush
    WATER_PER_SHOWER_MINUTE = 8_000.0  # ~8,000 mL per minute

    def __init__(self, model: str = "gpt-4o-mini"):
        self.model = model
        self.co2_rate = self.CO2_PER_1K_TOKENS.get(model, 0.4)
        self.water_rate = self.WATER_ML_PER_1K_TOKENS.get(model, 0.25)

    def _load_history(self) -> dict:
        """Load cumulative history from disk."""
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        return {
            "total_runs": 0,
            "total_prompt_tokens": 0,
            "total_completion_tokens": 0,
            "total_tokens": 0,
            "total_llm_calls": 0,
            "total_co2_grams": 0.0,
            "total_water_ml": 0.0,
            "runs": [],
        }

    def _save_history(self, history: dict):
        """Save cumulative history to disk."""
        with open(HISTORY_FILE, "w") as f:
            json.dump(history, f, indent=2)

    def _compute_equivalencies(self, co2_grams: float, water_ml: float = 0.0) -> dict:
        """Compute real-world equivalencies for a given CO2 and water amount."""
        return {
            "meters_driven": round(co2_grams / self.CO2_PER_METER_DRIVEN, 2),
            "google_searches": round(co2_grams / self.CO2_PER_GOOGLE_SEARCH, 2),
            "emails_sent": round(co2_grams / self.CO2_PER_EMAIL, 2),
            "smartphone_charges": round(co2_grams / self.CO2_PER_SMARTPHONE_CHARGE, 4),
            "glasses_of_water": round(water_ml / self.WATER_PER_GLASS, 4),
            "toilet_flushes": round(water_ml / self.WATER_PER_TOILET_FLUSH, 6),
            "shower_minutes": round(water_ml / self.WATER_PER_SHOWER_MINUTE, 6),
        }

    def calculate(self, prompt_tokens: int, completion_tokens: int, llm_calls: int) -> dict:
        """Calculate environmental impact from token usage.

        Args:
            prompt_tokens: Total input tokens used
            completion_tokens: Total output tokens generated
            llm_calls: Number of LLM API calls made

        Returns:
            Dictionary with impact metrics and equivalencies
        """
        total_tokens = prompt_tokens + completion_tokens
        co2_grams = (total_tokens / 1000) * self.co2_rate
        water_ml = (total_tokens / 1000) * self.water_rate

        return {
            "model": self.model,
            "token_usage": {
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": total_tokens,
                "llm_calls": llm_calls,
            },
            "emissions": {
                "co2_grams": round(co2_grams, 4),
                "co2_kg": round(co2_grams / 1000, 6),
                "water_ml": round(water_ml, 4),
                "water_liters": round(water_ml / 1000, 6),
            },
            "equivalencies": self._compute_equivalencies(co2_grams, water_ml),
        }

    def save_run(self, prompt_tokens: int, completion_tokens: int, llm_calls: int):
        """Save this run's data to the persistent history file."""
        stats = self.calculate(prompt_tokens, completion_tokens, llm_calls)
        history = self._load_history()

        history["total_runs"] += 1
        history["total_prompt_tokens"] += prompt_tokens
        history["total_completion_tokens"] += completion_tokens
        history["total_tokens"] += stats["token_usage"]["total_tokens"]
        history["total_llm_calls"] += llm_calls
        history["total_co2_grams"] = round(history["total_co2_grams"] + stats["emissions"]["co2_grams"], 4)
        history["total_water_ml"] = round(history.get("total_water_ml", 0.0) + stats["emissions"]["water_ml"], 4)

        history["runs"].append({
            "timestamp": datetime.now().isoformat(),
            "model": self.model,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": stats["token_usage"]["total_tokens"],
            "llm_calls": llm_calls,
            "co2_grams": stats["emissions"]["co2_grams"],
            "water_ml": stats["emissions"]["water_ml"],
        })

        self._save_history(history)
        return history

    def print_report(self, prompt_tokens: int, completion_tokens: int, llm_calls: int):
        """Print a formatted environmental impact report for this run and cumulative totals."""
        stats = self.calculate(prompt_tokens, completion_tokens, llm_calls)
        history = self.save_run(prompt_tokens, completion_tokens, llm_calls)

        # This run
        print(f"\n{'='*50}")
        print(f"  ENVIRONMENTAL IMPACT REPORT")
        print(f"  Model: {stats['model']}")
        print(f"{'='*50}")

        tokens = stats["token_usage"]
        print(f"\n  This Run:")
        print(f"    LLM calls:         {tokens['llm_calls']}")
        print(f"    Prompt tokens:     {tokens['prompt_tokens']}")
        print(f"    Completion tokens: {tokens['completion_tokens']}")
        print(f"    Total tokens:      {tokens['total_tokens']}")

        emissions = stats["emissions"]
        print(f"    CO2:               {emissions['co2_grams']}g")
        print(f"    Water:             {emissions['water_ml']}mL ({emissions['water_liters']}L)")

        eq = stats["equivalencies"]
        print(f"    ~ {eq['google_searches']} Google searches")

        # Cumulative
        cumulative_co2 = history["total_co2_grams"]
        cumulative_water = history.get("total_water_ml", 0.0)
        cumulative_eq = self._compute_equivalencies(cumulative_co2, cumulative_water)

        print(f"\n  Cumulative ({history['total_runs']} runs):")
        print(f"    Total LLM calls:   {history['total_llm_calls']}")
        print(f"    Total tokens:      {history['total_tokens']}")
        print(f"    Total CO2:         {cumulative_co2}g ({round(cumulative_co2 / 1000, 6)}kg)")
        print(f"    Total water:       {cumulative_water}mL ({round(cumulative_water / 1000, 6)}L)")
        print(f"\n  Cumulative Equivalencies:")
        print(f"    Driving a car:      {cumulative_eq['meters_driven']}m")
        print(f"    Google searches:    {cumulative_eq['google_searches']}")
        print(f"    Emails sent:        {cumulative_eq['emails_sent']}")
        print(f"    Smartphone charges: {cumulative_eq['smartphone_charges']}")
        print(f"    Glasses of water:   {cumulative_eq['glasses_of_water']}")
        print(f"    Toilet flushes:     {cumulative_eq['toilet_flushes']}")
        print(f"    Shower minutes:     {cumulative_eq['shower_minutes']}")

        # Tree threshold notification
        co2_before = cumulative_co2 - stats["emissions"]["co2_grams"]
        trees_before = int(co2_before / self.CO2_TREE_THRESHOLD)
        trees_now = int(cumulative_co2 / self.CO2_TREE_THRESHOLD)
        if trees_now > trees_before:
            print(f"\n  ** Your project's emissions equal planting {trees_now} tree(s)! **")
            print(f"  ** Consider offsetting: **")
            print(f"     https://tree-nation.com/plant-trees")
            print(f"     https://theoceancleanup.com/donate/")
            print(f"  ** Run `python3 offset.py` for details. **")

        print(f"{'='*50}")
