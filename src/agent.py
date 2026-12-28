"""Five-stage Party Planner pipeline (Interviewer -> 2 Workers -> Planner -> Approval -> Execute).

Owner: Bianca

Purpose:
- Stage 1 (Interviewer): fill `PartyBrief`; Python (`missing_required`, `apply_defaults`) decides when info is complete.
- Stage 2 (Workers): run separate Venue Worker and Menu Worker returning compact `VenueWorkerReport` / `MenuWorkerReport`.
- Stages 3-5: call Iulia's `planner.py`, preview plan + Ariadna's filtered guest list, ask separate approvals, then execute.

Hint:
- In `missing_required()`, verify that dates/budget actually appeared in what the user typed (prevents Gemini from guessing).
- Keep worker contexts isolated from the main history (Lab 3, Part 3) so token usage stays low.
"""
