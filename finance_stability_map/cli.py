"""CLI entrypoint for simple provider testing."""

from __future__ import annotations

import argparse
import sys

from finance_stability_map.providers.openai_provider import ProviderError, generate


def main() -> int:
    parser = argparse.ArgumentParser(description="Finance Stability Map CLI")
    parser.add_argument("prompt", help="Prompt text to send to OpenAI")
    parser.add_argument("--model", default=None, help="Optional model override")
    args = parser.parse_args()

    try:
        output = generate(
            messages=[{"role": "user", "content": args.prompt}],
            model=args.model,
        )
    except ProviderError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
