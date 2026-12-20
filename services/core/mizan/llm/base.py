"""The one interface every pipeline step uses to talk to a model.

Every LLM call in Mizan returns *structured* output (spec ADR 9): the caller passes a
Pydantic model, and gets back a validated instance of it, never free text. That is what
lets code (not the model) check grades, citations and outcomes.

`step` names the pipeline stage ("understand", "grade", "generate", ...). Real providers
use it for tracing and to pick the small vs strong model; the fake uses it to look up
scripted responses.
"""

from typing import Literal, Protocol, TypedDict, TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class Message(TypedDict):
    role: Literal["system", "user", "assistant"]
    content: str


class LLMProvider(Protocol):
    def complete_json(self, *, step: str, messages: list[Message], schema: type[T]) -> T: ...
