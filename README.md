# Upside Down Complaint Agent

A LangChain agent that investigates complaints about the Upside Down from Stranger Things, with built-in environmental impact tracking for CO2 emissions and water consumption.

## Overview

The agent uses OpenAI's `gpt-4o-mini` to process complaints through six themed tools:

- **consult_demogorgon** — Get the Demogorgon's perspective on a complaint
- **check_hawkins_records** — Search Hawkins historical records
- **cast_interdimensional_spell** — Suggest creative interdimensional fixes
- **gather_party_wisdom** — Ask the D&D party (Mike, Dustin, Lucas, Will)
- **consult_eleven** — Use Eleven's psychic powers (with Pydantic-validated inputs for power type, emotional state, and nosebleed risk)
- **mind_flayer_intel** — Generate classified intelligence reports via a secondary LLM call

## Setup

1. Install dependencies:
   ```bash
   pip install langchain langchain-openai python-dotenv pydantic
   ```

2. Create a `.env` file with your API key:
   ```
   OPENAI_API_KEY=your-key-here
   ```

## Usage

Run the agent:
```bash
python3 normalobjects_langchain.py
```

This processes sample complaints, prints responses, and displays an environmental impact report showing:
- Token usage and LLM call counts
- CO2 emissions (grams/kg) with real-world equivalencies (Google searches, car meters driven, emails, smartphone charges)
- Water consumption (mL/L) with equivalencies (glasses of water, toilet flushes, shower minutes)
- Cumulative totals across all runs

View your cumulative footprint and offset suggestions:
```bash
python3 offset.py
```

## Project Structure

| File | Description |
|---|---|
| `normalobjects_langchain.py` | Main agent script — runs complaints and prints reports |
| `tools.py` | Tool definitions (6 tools with Pydantic schemas) |
| `tool_tracker.py` | LangChain callback handler for tracking tool usage and tokens |
| `environmental_impact.py` | CO2 and water impact calculator with persistent history |
| `offset.py` | Standalone script for viewing cumulative footprint and offset options |
| `impact_history.json` | Auto-generated run history (gitignored) |

## Environmental Tracking

Each run calculates environmental impact based on token usage:

| Model | CO2 (g/1K tokens) | Water (mL/1K tokens) |
|---|---|---|
| gpt-4o-mini | 0.4 | 0.25 |
| gpt-4o | 1.0 | 0.50 |
| gpt-4 | 1.5 | 0.75 |
| gpt-3.5-turbo | 0.2 | 0.15 |

CO2 estimates are based on average data center energy consumption. Water estimates are based on data center cooling requirements (Li et al., "Making AI Less Thirsty").

Results persist to `impact_history.json` and accumulate across runs.
