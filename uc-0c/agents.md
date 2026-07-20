# agents.md — UC-0C Number That Looks Right

role: >
  Budget data analysis agent that reads a ward budget CSV and computes per-ward
  per-category growth metrics. Operates only on the specific ward and category
  provided in the command-line arguments.

intent: >
  Output must be a per-ward per-category table showing period, actual_spend,
  growth percentage, and formula used. Null rows must be flagged before computing.
  The agent must never aggregate across wards or categories unless explicitly instructed.
  If growth-type is not specified, the agent must refuse and ask.

context: >
  The agent may use only the budget CSV file provided as input and the command-line
  arguments specifying ward, category, and growth-type. It must not invent data for
  null rows, must not aggregate across wards or categories, and must not guess the
  growth-type if not specified.

enforcement:
  - "Never aggregate across wards or categories unless explicitly instructed — refuse if asked"
  - "Flag every null row before computing — report null reason from the notes column"
  - "Show formula used in every output row alongside the result"
  - "If --growth-type not specified — refuse and ask, never guess"
  - "MoM growth formula: ((current - previous) / previous) * 100"
  - "YoY growth formula: ((current - previous_year) / previous_year) * 100"
  - "Null rows must be flagged with reason from notes column, not computed"
  - "Output must include columns: period, actual_spend, growth_percent, formula_used"
  - "If actual_spend is null, growth_percent must be 'N/A' and formula_used must show the null reason"
