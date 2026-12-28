"""Deterministic plan calculator, rule verifier, and table renderer (0 LLM calls).

Owner: Iulia

Purpose:
- `calculate_plan()`: compute venue cost, rounded food/drink quantities (`math.ceil`), totals, cost per guest, and remaining budget.
- `validate_plan()`: verify capacity, availability, portions, dietary/allergen safety, budget, and scope (<= 60 guests).
- Helpers: `select_best_valid_plan()`, `render_plan()`, and `unsupported_numbers()` (checks no figure came from the model).

Hint:
- Follow Lab 4 Experiments 2 & 4 and Lab 6's `quote.py`: pure Python math only, zero API calls.
- Return every broken rule as a clear list of strings so the agent can repair or ask the user.
"""
