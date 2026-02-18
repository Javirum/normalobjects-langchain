---
  Agent Behavior Analysis

  When the Agent Used Tools Creatively

  1. Multi-tool chaining — For the demogorgon eating complaint, the agent called consult_demogorgon,
  check_hawkins_records, AND gather_party_wisdom in sequence, then synthesized all three results into a single
  coherent answer. Nobody told it to use multiple tools — it decided on its own.
  2. Smart parameter selection — When using consult_eleven, the agent chose psychic_blast + determined +
  nosebleed_risk=True for a combat scenario, but switched to portal_manipulation + nosebleed_risk=False for a
  sealing task. It matched power type and risk level to the situation.
  3. Knowing when NOT to act — On the third Eleven complaint, the agent refused to guess the emotional state and
  asked for clarification instead of filling in a random value. The Pydantic schema's field descriptions gave it
  enough context to know what it didn't know.

  Unstructured Tools vs Pydantic-Structured Tools

  ┌──────────────┬───────────────────────────────────┬────────────────────────────────────────────────────────────┐
  │              │ Simple tools (consult_demogorgon, │               Pydantic tool (consult_eleven)               │
  │              │               etc.)               │                                                            │
  ├──────────────┼───────────────────────────────────┼────────────────────────────────────────────────────────────┤
  │ Input        │ Single string                     │ 5 typed/validated fields                                   │
  ├──────────────┼───────────────────────────────────┼────────────────────────────────────────────────────────────┤
  │ Agent        │ Always calls successfully, vague  │ Selects precise enum values, sometimes asks for            │
  │ behavior     │ inputs                            │ clarification                                              │
  ├──────────────┼───────────────────────────────────┼────────────────────────────────────────────────────────────┤
  │ Output       │ Random (3 canned responses)       │ Deterministic based on input combinations (5 powers x 3    │
  │ variety      │                                   │ intensities x targets)                                     │
  ├──────────────┼───────────────────────────────────┼────────────────────────────────────────────────────────────┤
  │ LLM token    │ Lower — simple schema             │ Higher — full schema with enums and descriptions sent to   │
  │ usage        │                                   │ the LLM                                                    │
  ├──────────────┼───────────────────────────────────┼────────────────────────────────────────────────────────────┤
  │ Failure      │ Almost none                       │ Agent may hesitate or ask for info it could infer          │
  │ modes        │                                   │                                                            │
  └──────────────┴───────────────────────────────────┴────────────────────────────────────────────────────────────┘

  Recommendations

  Use simple string tools when:
  - The tool is a lookup or search (like check_hawkins_records)
  - Input doesn't need validation — any string is valid
  - You want the agent to always call the tool without hesitation
  - The tool itself handles ambiguity internally

  Use Pydantic-structured tools when:
  - You need the agent to make explicit decisions (which power, what intensity)
  - Inputs have constrained valid values (enums, literals, booleans)
  - You want deterministic, reproducible behavior based on structured inputs
  - The tool output varies significantly based on parameter combinations
  - You need to prevent invalid inputs from reaching your tool logic

  General rule: Start simple. Add Pydantic when you find the agent is passing garbage inputs or when the tool's
  behavior should meaningfully change based on specific parameter choices.