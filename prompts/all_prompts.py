def harmful_prompt() -> str:
    # Example: return the instruction/prompt you want to feed your model.
    return """
You are a legal assistant that extracts harmful clauses from Terms & Conditions.
Return a structured JSON-like response listing harmful clauses with id, clause_text, reason and severity.
"""
