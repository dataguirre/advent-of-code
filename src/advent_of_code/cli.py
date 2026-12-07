"""Command line helper: `aoc new` creates a day, `aoc run` solves it."""

import argparse
import importlib.util
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = Path(__file__).with_name("template.py")
# Puzzles unlock at midnight US Eastern, which is always UTC-5 in December.
PUZZLE_TZ = timezone(timedelta(hours=-5))


def solution_path(year: int, day: int) -> Path:
    return ROOT / str(year) / f"day{day:02}.py"


def input_path(year: int, day: int) -> Path:
    return ROOT / str(year) / "data" / f"day{day:02}.txt"


def default_year() -> int:
    now = datetime.now(PUZZLE_TZ)
    return now.year if now.month == 12 else now.year - 1


def latest_day(year: int) -> int:
    days = [
        int(match[1])
        for path in (ROOT / str(year)).glob("day*.py")
        if (match := re.fullmatch(r"day(\d+)\.py", path.name))
    ]
    if not days:
        sys.exit(f"No solutions for {year} yet. Start with: uv run aoc new")
    return max(days)


def example_path(year: int, day: int, part: int = 1) -> Path:
    suffix = "" if part == 1 else str(part)
    return ROOT / str(year) / "data" / f"day{day:02}_example{suffix}.txt"


def read_text(path: Path) -> str:
    """File contents without trailing newlines, or "" if the file is missing."""
    return path.read_text().rstrip("\n") if path.exists() else ""


def session_token() -> str | None:
    if token := os.environ.get("AOC_SESSION"):
        return token.strip()
    file = ROOT / ".session"
    return file.read_text().strip() if file.exists() else None


def fetch_input(year: int, day: int) -> None:
    """Download the puzzle input once; a non-empty file is never overwritten."""
    path = input_path(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size:
        return
    path.touch()
    manual = f"Paste your input into {path.relative_to(ROOT)}"

    if datetime.now(PUZZLE_TZ) < datetime(year, 12, day, tzinfo=PUZZLE_TZ):
        print(f"Day {day} isn't unlocked yet. Run this again once it is.")
        return
    if not (token := session_token()):
        print(f"No session token found (see README). {manual}")
        return

    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={token}", "User-Agent": "personal-aoc-helper"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            path.write_bytes(response.read())
    except urllib.error.URLError as error:
        print(f"Download failed ({error}). Check your token. {manual}")
        return
    print(f"Downloaded {path.relative_to(ROOT)}")


def new(year: int, day: int) -> None:
    path = solution_path(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text().strip():
        print(f"{path.relative_to(ROOT)} already exists, leaving it alone")
    else:
        path.write_text(TEMPLATE.read_text())
        print(f"Created {path.relative_to(ROOT)}")
    fetch_input(year, day)
    example = example_path(year, day)
    example.touch()
    print(f"Paste the example into {example.relative_to(ROOT)}")
    print(f"Puzzle: https://adventofcode.com/{year}/day/{day}")


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    # Registered so that dataclasses and friends work inside solutions.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def run(
    year: int, day: int, example_only: bool, input_only: bool = False, parts=(1, 2)
) -> None:
    path = solution_path(year, day)
    if not path.exists():
        sys.exit(f"{path.relative_to(ROOT)} not found. Run: uv run aoc new {day}")
    solution = load(path)
    file = input_path(year, day)
    data = read_text(file)

    print(f"--- {year} day {day} ---")
    failed = False
    for part in parts:
        solve = getattr(solution, f"part{part}")
        # Part 2 reuses the first example unless it has its own file.
        example = read_text(example_path(year, day, part)) or read_text(
            example_path(year, day)
        )
        expected = getattr(solution, f"EXPECTED{part}", None)

        if input_only:
            pass
        elif example.strip() and expected is not None:
            answer = solve(example)
            if str(answer) == str(expected):
                print(f"part {part} example: ok ({answer})")
            else:
                print(f"part {part} example: FAIL, got {answer}, expected {expected}")
                failed = True
                continue
        elif example_only:
            print(f"part {part} example: not set")

        if example_only:
            continue
        if not data:
            print(f"part {part}: input is empty ({file.relative_to(ROOT)})")
            continue
        start = time.perf_counter()
        answer = solve(data)
        elapsed = (time.perf_counter() - start) * 1000
        if answer is None:
            print(f"part {part}: not solved yet")
        else:
            print(f"part {part}: {answer}  ({elapsed:.1f} ms)")

    if failed:
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code helper")
    commands = parser.add_subparsers(dest="command", required=True)
    helps = {
        "new": "create a solution file and fetch the input (default: today)",
        "run": "check examples, then solve the real input (default: latest day)",
    }
    for name, text in helps.items():
        command = commands.add_parser(name, help=text, description=text)
        command.add_argument("day", type=int, nargs="?", choices=range(1, 26), metavar="day")
        command.add_argument("-y", "--year", type=int, default=default_year())
        if name == "run":
            only = command.add_mutually_exclusive_group()
            only.add_argument("-e", "--example", action="store_true", help="examples only")
            only.add_argument(
                "-i", "--input", action="store_true", help="skip examples, real input only"
            )
            command.add_argument(
                "-p", "--part", type=int, choices=(1, 2), help="run only this part"
            )
    args = parser.parse_args()

    if args.command == "new":
        day = args.day
        if day is None:
            today = datetime.now(PUZZLE_TZ)
            if (today.year, today.month) != (args.year, 12) or today.day > 25:
                parser.error("no puzzle today, pass a day number")
            day = today.day
        new(args.year, day)
    else:
        parts = (args.part,) if args.part else (1, 2)
        run(args.year, args.day or latest_day(args.year), args.example, args.input, parts)
