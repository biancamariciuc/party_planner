"""Guarded ReAct execution loop, HITL approval gate, and trace recorder.

Owner: Bianca

Purpose:
- Run tool-calling loops with hard limits checked before every call (max 15 steps, 20 tool calls, 12,000 tokens).
- Pause for separate human approvals before `simulate_booking` and `simulate_invitations` (pass rejection feedback back to the model).
- Write every model and tool call to `traces/*.jsonl` and stop cleanly with partial results if a limit is hit.

Hint:
- Start from Lab 3's `agent_core.py` and add Lab 6's `max_prompt_tokens` check + JSONL trace hook.
- Keep `call_llm` easy to monkeypatch with a fake model so guardrails can be tested with 0 API calls.
"""
