"""OpenAI provider for text generation."""

from __future__ import annotations

import importlib
import importlib.util
import os
from functools import lru_cache
from typing import Any, Sequence

DEFAULT_MODEL = os.getenv("MODEL", "gpt-4o-mini")


class ProviderError(RuntimeError):
    """Raised when provider setup or inference fails with a user-facing error."""


def _require_dependency(module_name: str, package_name: str) -> None:
    if importlib.util.find_spec(module_name) is None:
        raise ProviderError(
            f"Missing dependency '{package_name}'. Install it to use the OpenAI provider."
        )


def _load_dotenv() -> None:
    _require_dependency("dotenv", "python-dotenv")
    dotenv_module = importlib.import_module("dotenv")
    dotenv_module.load_dotenv()


@lru_cache(maxsize=1)
def _get_openai_module() -> Any:
    _require_dependency("openai", "openai")
    return importlib.import_module("openai")


@lru_cache(maxsize=1)
def _get_client() -> Any:
    _load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ProviderError(
            "Missing OPENAI_API_KEY. Set it in your environment or in a local .env file."
        )

    openai_module = _get_openai_module()
    return openai_module.OpenAI(api_key=api_key)


def _is_quota_error(exc: Exception) -> bool:
    code = getattr(exc, "code", None)
    if code == "insufficient_quota":
        return True

    body: Any = getattr(exc, "body", None)
    if isinstance(body, dict):
        err = body.get("error")
        if isinstance(err, dict) and err.get("code") == "insufficient_quota":
            return True

    return "insufficient_quota" in str(exc).lower()


def generate(messages: Sequence[dict[str, Any]], model: str | None = None) -> str:
    """Generate text from chat messages."""
    client = _get_client()
    selected_model = model or os.getenv("MODEL", DEFAULT_MODEL)
    openai_module = _get_openai_module()

    try:
        response = client.chat.completions.create(
            model=selected_model,
            messages=list(messages),
        )
    except openai_module.RateLimitError as exc:
        if _is_quota_error(exc):
            raise ProviderError(
                "OpenAI quota exceeded (insufficient_quota). "
                "Check billing/usage limits and try again."
            ) from exc
        raise ProviderError(f"OpenAI rate limit error: {exc}") from exc
    except openai_module.APIStatusError as exc:
        if _is_quota_error(exc):
            raise ProviderError(
                "OpenAI quota exceeded (insufficient_quota). "
                "Check billing/usage limits and try again."
            ) from exc
        raise ProviderError(f"OpenAI API error ({exc.status_code}): {exc}") from exc
    except openai_module.OpenAIError as exc:
        raise ProviderError(f"OpenAI request failed: {exc}") from exc

    text = response.choices[0].message.content if response.choices else None
    if not text:
        raise ProviderError("OpenAI returned an empty response.")

    return text
