import pytest
from pydantic import BaseModel, ValidationError

from mizan.llm import FakeLLM, LLMProvider, UnscriptedCallError


class Grade(BaseModel):
    chunk: str
    grade: str


def test_returns_scripted_responses_in_order_as_validated_models() -> None:
    llm: LLMProvider = FakeLLM(
        {"grade": [{"chunk": "C1", "grade": "applies"}, {"chunk": "C2", "grade": "partial"}]}
    )
    first = llm.complete_json(step="grade", messages=[], schema=Grade)
    second = llm.complete_json(step="grade", messages=[], schema=Grade)
    assert (first.chunk, second.grade) == ("C1", "partial")


def test_invalid_scripted_output_fails_validation_like_a_real_model_would() -> None:
    llm = FakeLLM({"grade": [{"chunk": "C1"}]})
    with pytest.raises(ValidationError):
        llm.complete_json(step="grade", messages=[], schema=Grade)


def test_unscripted_step_is_an_error_not_a_silent_default() -> None:
    llm = FakeLLM()
    with pytest.raises(UnscriptedCallError):
        llm.complete_json(step="generate", messages=[], schema=Grade)


def test_records_calls_for_assertions() -> None:
    llm = FakeLLM({"grade": [{"chunk": "C1", "grade": "applies"}]})
    llm.complete_json(step="grade", messages=[{"role": "user", "content": "hi"}], schema=Grade)
    assert llm.calls == [("grade", [{"role": "user", "content": "hi"}])]
