"""Run with python -m ai.smoke_test from the project root."""

import sys

from .llm_client import DEFAULT_MODEL, LLMError, complete


def main() -> int:
    try:
        complete("Reply with the single word OK.", model=DEFAULT_MODEL)
    except LLMError as error:
        print(f"FAIL. {error}", file=sys.stderr)
        return 1

    print("PASS. GroqCloud returned an assistant response.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
