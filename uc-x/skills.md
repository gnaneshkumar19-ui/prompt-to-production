# skills.md — UC-X Ask My Documents

skills:
  - name: retrieve_documents
    description: >
      Load all three policy files (policy_hr_leave.txt, policy_it_acceptable_use.txt,
      policy_finance_reimbursement.txt) and index their content by document name and
      section number. Returns a structured index for fast lookup.
    input:
      - document_paths: list of strings (paths to the 3 policy files)
    output:
      - documents: dict with keys: doc_name, sections: list of dicts with keys: section_number, title, content

  - name: answer_question
    description: >
      Search the indexed documents for a question and return a single-source answer
      with citation, or the refusal template if the question is not covered in any
      document. Must never blend claims from multiple documents.
    input:
      - question: string (user's question)
      - documents: structured index from retrieve_documents
    output:
      - answer: string (either factual answer with citation or refusal template)
      - source: string (document name + section number, or "N/A" for refusal)
      - confidence: one of [high, medium, low]
