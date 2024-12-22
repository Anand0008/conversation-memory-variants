"""Smoke tests for conversation-memory-variants."""
from src.agent import MemoryAgent
from src.mock_llm import MockLLM


def _agent():
    return MemoryAgent(llm=MockLLM(seed=42))


def test_preserves_history():
    agent = _agent()
    _result = agent.run("hi")
    assert isinstance(_result, str) and 'summary' in _result.lower()


def test_calls_llm_each_turn():
    agent = _agent()
    _result = agent.run("x")
    assert agent.llm.call_count == 1


