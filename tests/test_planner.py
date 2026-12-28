"""Unit tests for deterministic math and plan verification (0 API calls).

Owner: Iulia

Purpose:
- Verify the Section 3 reference example (20 guests -> 1,296 lei total, 64.80/guest, 204 lei remaining).
- Verify `validate_plan()` rejects capacity conflicts (25 vs 60), over-budget plans, missing availability,
  insufficient portions, missing allergen metadata, and >60 guests.

Hint:
- Run with `pytest tests/test_planner.py -v` — should pass in under 1 second with no API key.
"""
