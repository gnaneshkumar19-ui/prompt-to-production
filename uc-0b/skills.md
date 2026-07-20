# skills.md — UC-0B Summary That Changes Meaning

skills:
  - name: retrieve_policy
    description: >
      Load a .txt policy file and return its content as structured numbered sections.
      Parses the document into a list of clause objects, each containing clause number,
      title, and full text content.
    input:
      - file_path: string (path to policy_hr_leave.txt)
    output:
      - clauses: list of dicts with keys: clause_number, title, content

  - name: summarize_policy
    description: >
      Take structured policy sections and produce a compliant summary preserving all
      numbered clauses and their obligations. Multi-condition obligations must preserve
      ALL conditions. Output must never add information not in the source document.
    input:
      - clauses: list of clause objects from retrieve_policy
    output:
      - summary: string (complete policy summary with all 10 clauses)
      - flags: list of clause numbers that were quoted verbatim due to meaning loss risk
