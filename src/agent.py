"""MemoryAgent — Maintains a running history and summarises it on each turn."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MemoryAgent:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        if not hasattr(self, '_hist'):
            self._hist: list[str] = []
        self._hist.append(user_input)
        summary = self.llm.respond(f'Summarize the conversation: {self._hist}')
        return summary
