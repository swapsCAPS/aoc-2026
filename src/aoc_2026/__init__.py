import argparse
import importlib
from pydantic import BaseModel, ImportString, PositiveInt


class Args(BaseModel):
    fn: ImportString


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="aoc-2026",
        description="Pythoooon",
        epilog="swapsCAPS",
    )
    parser.add_argument("fn", help="day_1.part1")

    parsed = parser.parse_args()

    args = Args(fn=f"aoc_2026.{parsed.fn}")

    args.fn()
