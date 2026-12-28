"""Sandbox safety, recipient protection, HITL approval, and guardrail tests (0 API calls).

Owner: Ariadna (with Bianca for harness tests)

Purpose:
- Prove the honoree (Ioana) is excluded and duplicates are removed from the recipient list (Project 7 "Also required").
- Prove booking/invitation tools stay inside `sandbox/`, enforce `operation_id`, and resist prompt-injection traps (Req 7).
- Prove `agent_core.py` enforces approvals, `max_steps`, and `max_prompt_tokens` cleanly.

Hint:
- Use pytest's `tmp_path` for sandbox writes and a scripted fake `call_llm` (Lab 6 demo pattern) for 0-API harness tests.
"""
