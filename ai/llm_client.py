"""Small GroqCloud client for chat completions."""

import os
import re

from groq import APIConnectionError, APIError, APIStatusError, APITimeoutError, Groq
from groq.types.chat.completion_create_params import ResponseFormat

DEFAULT_MODEL = "openai/gpt-oss-20b"


class LLMError(RuntimeError):
    """A Groq request or configuration failure safe to report to callers."""


def _status_message(error: APIStatusError, api_key: str, prompt: str) -> str:
    details = error.body
    if isinstance(details, dict):
        details = details.get("error", details)
    if not isinstance(details, dict):
        details = {}

    code = details.get("code")
    if (
        not isinstance(code, str)
        or not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", code)
        or api_key in code
        or code.lower().startswith("gsk_")
    ):
        code = "unavailable"

    message = details.get("message")
    if isinstance(message, str):
        message = message.replace(api_key, "[redacted]")
        if prompt:
            message = message.replace(prompt, "[redacted]")
        # Omit messages that could contain serialized data or header dumps.
        if not message.isprintable() or re.search(
            r"authorization|bearer\s|cookie|headers|https?://|gsk_|[{}<>]",
            message,
            re.IGNORECASE,
        ):
            message = None
    message = message.strip()[:300] if message else ""
    return f"GroqCloud returned HTTP {error.status_code} (code {code}). {message or 'API message unavailable.'}"


def complete(
    prompt: str, *, model: str | None = None, response_format: ResponseFormat | None = None
) -> str:
    """Return the assistant's text using the configured GroqCloud model."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise LLMError("Set GROQ_API_KEY before calling GroqCloud.")
    selected_model = model or os.environ.get("GROQ_MODEL", "").strip() or DEFAULT_MODEL
    options = {"response_format": response_format} if response_format is not None else {}

    try:
        with Groq(
            api_key=api_key,
            base_url="https://api.groq.com",
            timeout=20.0,
            max_retries=2,
        ) as client:
            response = client.chat.completions.create(
                model=selected_model,
                messages=[{"role": "user", "content": prompt}],
                **options,
            )
    except APITimeoutError:
        raise LLMError("GroqCloud request timed out.") from None
    except APIConnectionError:
        raise LLMError("Could not connect to GroqCloud.") from None
    except APIStatusError as error:
        raise LLMError(_status_message(error, api_key, prompt)) from None
    except APIError:
        raise LLMError("GroqCloud request failed.") from None

    content = response.choices[0].message.content if response.choices else None
    if not isinstance(content, str) or not content.strip():
        raise LLMError("GroqCloud returned no assistant text.")
    return content.strip()
