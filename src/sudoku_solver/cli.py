"""
CLI user input and interface.
"""
import argparse
import logging
import sys

from .board import BoardError, is_solved
from .solve import solve_puzzle


def arg_parse() -> argparse.Namespace:
    """Parse and validate command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Solve a sudoku puzzle from a file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
        Usage:
        python -m sudoku_solver tests/puzzles/sudoku_9x9.txt
        python sudoku_solver --help
        """,
        )
    parser.add_argument(
        "file", type=str,
        help="Path to puzzle file (one row per line, '.' for empty cells).",
        )
    parser.add_argument(
        "--debug", action="store_true",
        help="Show solve steps.",
        )
    return parser.parse_args()


def cli() -> int:
    """Handles user input/interface and returns exit code."""
    args = arg_parse()
    logging.basicConfig(
        level=logging.DEBUG if args.debug else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s"
    )
    try:
        with open(args.file, encoding="utf-8") as f:
            data = [line.strip() for line in f if line.strip()]
        board = solve_puzzle(data)
        print(board)
        if not is_solved(board):
            print("Error: puzzle could not be solved with current strategies.", file=sys.stderr)
            return 1
    except (OSError, BoardError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    return 0
