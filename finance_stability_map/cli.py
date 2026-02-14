"""Command-line interface for finance stability map."""

import argparse

from .orchestrator import run_analysis
from .schemas import InstitutionMetrics


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Compute a finance stability score")
    parser.add_argument("--name", required=True)
    parser.add_argument("--capital-ratio", type=float, required=True)
    parser.add_argument("--liquidity-ratio", type=float, required=True)
    parser.add_argument("--npl-ratio", type=float, required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    metrics = InstitutionMetrics(
        name=args.name,
        capital_ratio=args.capital_ratio,
        liquidity_ratio=args.liquidity_ratio,
        npl_ratio=args.npl_ratio,
    )
    result = run_analysis(metrics)
    print(result["report"])
    print("\n## Narrative")
    print(result["summary"])


if __name__ == "__main__":
    main()
