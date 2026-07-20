# skills.md — UC-0C Number That Looks Right

skills:
  - name: load_dataset
    description: >
      Read the ward budget CSV file, validate that required columns exist (period, ward,
      category, budgeted_amount, actual_spend, notes), report null count and which rows
      contain nulls before returning the data.
    input:
      - file_path: string (path to ward_budget.csv)
    output:
      - data: list of row dicts
      - null_rows: list of dicts with keys: period, ward, category, notes
      - total_rows: int
      - null_count: int

  - name: compute_growth
    description: >
      Take ward, category, and growth_type parameters and compute per-period growth
      table for the specified ward and category. Returns period, actual_spend,
      growth_percent, and formula_used for each period. Null rows are flagged with
      reason from notes column.
    input:
      - ward: string (e.g., "Ward 1 – Kasba")
      - category: string (e.g., "Roads & Pothole Repair")
      - growth_type: one of [MoM, YoY]
      - data: list of row dicts from load_dataset
    output:
      - growth_table: list of dicts with keys: period, actual_spend, growth_percent, formula_used
