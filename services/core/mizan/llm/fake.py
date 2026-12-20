"""A deterministic stand-in for a real model, used in every test and in CI.

You script what each pipeline step should return; the fake validates it against the
requested schema exactly as a real provider would. Unit tests therefore cost nothing,
never flake, and can force any path (refuse, ask, answer, bad quote) on demand.
"""

from collections import defaultdict, deque
from typing import Any

from mizan.llm.base import Message, T


class UnscriptedCallError(AssertionError):
    """Raised when code calls a step the test did not script: a sign of an unexpected call."""


class FakeLLM:
    def __init__(self, script: dict[str, list[dict[str, Any]]] | None = None) -> None:
        self._queues: dict[str, deque[dict[str, Any]]] = defaultdict(deque)
        self.calls: list[tuple[str, list[Message]]] = []
        for step, responses in (script or {}).items():
            self._queues[step].extend(responses)

    def add(self, step: str, response: dict[str, Any]) -> None:
        self._queues[step].append(response)

    def complete_json(self, *, step: str, messages: list[Message], schema: type[T]) -> T:
        self.calls.append((step, messages))
        if not self._queues[step]:
            raise UnscriptedCallError(f"FakeLLM has no scripted response left for step {step!r}")
        return schema.model_validate(self._queues[step].popleft())
