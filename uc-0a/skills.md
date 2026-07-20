# skills.md — UC-0A Complaint Classifier

skills:
  - name: classify_complaint
    description: >
      Classify a single complaint row into category, priority, reason, and flag.
      Takes a dictionary with keys: complaint_id, description. Returns a dictionary
      with keys: complaint_id, category, priority, reason, flag.
    input:
      - complaint_id: string
      - description: string
    output:
      - complaint_id: string
      - category: one of [Pothole, Flooding, Streetlight, Waste, Noise, Road Damage, Heritage Damage, Heat Hazard, Drain Blockage, Other]
      - priority: one of [Urgent, Standard, Low]
      - reason: string (must cite specific words from description)
      - flag: NEEDS_REVIEW or blank

  - name: batch_classify
    description: >
      Read an input CSV file with complaint rows, apply classify_complaint to each row,
      and write results to an output CSV file. Must handle nulls gracefully, not crash
      on bad rows, and produce output even if some rows fail classification.
    input:
      - input_path: string (path to test_[city].csv)
      - output_path: string (path to results_[city].csv)
    output:
      - Writes CSV with columns: complaint_id, category, priority, reason, flag
