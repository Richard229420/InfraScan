"""Initial command-line interface."""

import argparse
from collections.abc import Sequence

from infrascan import __version__


def build_parser() -> argparse.ArgumentParser:
    """Construct the command parser."""
    parser = argparse.ArgumentParser(
        prog="infrascan", description="Automated hardware and software inventory"
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and display help until inventory commands are implemented."""
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
