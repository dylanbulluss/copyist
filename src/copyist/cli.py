"""Command-line interface for Copyist."""

from __future__ import annotations

import argparse
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    """Create the Copyist command-line parser."""
    return argparse.ArgumentParser(
        prog="copyist",
        description="Copyist command-line interface.",
    )


def main(argv: Sequence[str] | None = None) -> None:
    """Run the command-line interface."""
    build_parser().parse_args(argv)
