"""Entry point for conversation-memory-variants.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import MemoryAgent
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=31)
    agent = MemoryAgent(llm=llm)
    print(agent.run('Hello, how are you?'))


if __name__ == "__main__":
    main()
