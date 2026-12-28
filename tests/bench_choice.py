"""Measured architectural comparison benchmark (Lab 6 Requirement 9).

Owner: Iulia

Purpose:
- Compare Variant A (single monolithic agent reading all fixtures) vs. Variant B (orchestrator + Venue & Menu workers)
  across N runs on the same scenarios and print a summary table (pass rate, model calls, tokens).

Hint:
- Follow Lab 3 Part 3 and Lab 6 Req 9: state exact number of runs N, explain which variant you keep and why,
  and do NOT compare wall-clock time (503 retries dominate it).
"""
