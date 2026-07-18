"""Thin Anthropic API wrapper with cost accounting and a hard budget guard.

The `anthropic` package is imported lazily so unit tests and offline commands
(validate, scan, render) never need it installed.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field

# USD per million tokens (input, output). Update alongside models.toml entries.
PRICES = {
    "claude-sonnet-4-5": (3.0, 15.0),
    "claude-haiku-4-5": (1.0, 5.0),
    "claude-opus-4-8": (15.0, 75.0),
}


def _price_for(model: str) -> tuple[float, float]:
    for prefix, price in PRICES.items():
        if model.startswith(prefix):
            return price
    return (3.0, 15.0)  # conservative default


class BudgetExceeded(RuntimeError):
    pass


@dataclass
class LLMClient:
    max_usd: float = 10.0
    spent_usd: float = 0.0
    calls: int = 0
    _client: object = field(default=None, repr=False)

    def _ensure(self):
        if self._client is None:
            import anthropic  # lazy

            if not os.environ.get("ANTHROPIC_API_KEY"):
                raise RuntimeError("ANTHROPIC_API_KEY is not set")
            self._client = anthropic.Anthropic()
        return self._client

    def complete(
        self,
        model: str,
        prompt: str,
        system: str | None = None,
        max_tokens: int = 4096,
        temperature: float = 1.0,
    ) -> tuple[str, dict]:
        """Single-turn completion. Returns (text, usage dict)."""
        if self.spent_usd >= self.max_usd:
            raise BudgetExceeded(f"budget cap ${self.max_usd:.2f} reached after {self.calls} calls")
        client = self._ensure()
        kwargs = dict(
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}],
        )
        if system:
            kwargs["system"] = system
        resp = client.messages.create(**kwargs)
        text = "".join(b.text for b in resp.content if b.type == "text")
        in_tok, out_tok = resp.usage.input_tokens, resp.usage.output_tokens
        p_in, p_out = _price_for(model)
        cost = (in_tok * p_in + out_tok * p_out) / 1_000_000
        self.spent_usd += cost
        self.calls += 1
        return text, {"input_tokens": in_tok, "output_tokens": out_tok, "cost_usd": cost}
