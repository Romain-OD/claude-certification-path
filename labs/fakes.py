"""Scripted stand-ins for the Anthropic client, so tests run offline and free.

    client = FakeClient([reply(tool_use("get_order", {"order_id": "ORD-1001"})), reply(text("Done."))])
    ... your code calls client.messages.create(...) twice ...
    client.calls  # the kwargs of every call, deep-copied at call time
"""

from __future__ import annotations

import copy
import itertools
from collections.abc import Callable

from anthropic.types import Message, TextBlock, ToolUseBlock, Usage

_ids = itertools.count(1)


def text(t: str) -> TextBlock:
    return TextBlock(type="text", text=t)


def tool_use(name: str, input: dict, id: str | None = None) -> ToolUseBlock:
    return ToolUseBlock(type="tool_use", id=id or f"toolu_{next(_ids):04d}", name=name, input=input)


def reply(*blocks, stop_reason: str | None = None) -> Message:
    """An assistant Message. stop_reason defaults to tool_use if any block is a tool call, else end_turn."""
    if stop_reason is None:
        stop_reason = "tool_use" if any(b.type == "tool_use" for b in blocks) else "end_turn"
    return Message(
        id=f"msg_{next(_ids):04d}",
        type="message",
        role="assistant",
        model="fake-model",
        content=list(blocks),
        stop_reason=stop_reason,
        stop_sequence=None,
        usage=Usage(input_tokens=100, output_tokens=20),
    )


Script = list[Message] | Callable[[dict], Message]


class _Messages:
    def __init__(self, script: Script):
        self._script = script if callable(script) else list(script)
        self.calls: list[dict] = []

    def _next(self, kwargs: dict) -> Message:
        self.calls.append(copy.deepcopy(kwargs))
        if callable(self._script):
            return self._script(kwargs)
        if not self._script:
            raise AssertionError("FakeClient: no scripted reply left; your code called Claude more times than expected")
        return self._script.pop(0)

    def create(self, **kwargs) -> Message:
        return self._next(kwargs)


class _AsyncMessages(_Messages):
    async def create(self, **kwargs) -> Message:  # type: ignore[override]
        return self._next(kwargs)


class FakeClient:
    """Drop-in for anthropic.Anthropic: replies come from a script, calls are recorded."""

    _messages_cls = _Messages

    def __init__(self, script: Script):
        self.messages = self._messages_cls(script)

    @property
    def calls(self) -> list[dict]:
        return self.messages.calls


class FakeAsyncClient(FakeClient):
    """Drop-in for anthropic.AsyncAnthropic."""

    _messages_cls = _AsyncMessages
