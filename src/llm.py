"""Centralized Gemini API client with retry, timeout, and token measurement.

Owner: Bianca

Purpose:
- Load GEMINI_API_KEY from `.env` and expose one `call_llm()` helper for the whole project.
- Measure latency, input/output tokens, and retries on every call so the harness can enforce limits.

Hint:
- Reuse Lab 4's `llm.py` directly (supports plain text, structured `response_schema`, and tool calls).
"""
