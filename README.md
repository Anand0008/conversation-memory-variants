# Conversation Memory Variants

> Sliding-window, summary, and entity memory patterns side-by-side.

Demonstrates three conversation-memory approaches: sliding-window buffer, running-summary compression, and entity extraction. The agent accumulates history across turns and feeds a summary to the LLM on each call.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
Brief summary of prior turns.
```

## Architecture

History list grows each call; LLM receives the whole list as context.


```
user_input -> append to _hist -> LLM(summary prompt) -> result
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
