# Advent of Code
Silly me. I deleted my previous repository and couldn't recover it. This is my new one. Claude helped me set up things pretty quick, with a cool workflow ngl. Ofc, not using AI for solving the puzzles :-) 

Here are my records from the years so far. I'm planning to go back and finish them all, if time (or my questionable skills) ever allows.
<div align="center"><img width="365" height="443" alt="image" src="https://github.com/user-attachments/assets/4f80d0ee-6dd4-4edc-814a-5e4fd5b83635" />
</div>

## Daily workflow

```bash
uv run aoc new        # creates today's solution and downloads the input
# paste the example into 2026/data/dayNN_example.txt,
# set EXPECTED1 in 2026/dayNN.py, then write part1
uv run aoc run        # checks the example, then solves your input
```

| Command                 | What it does                      |
| ----------------------- | --------------------------------- |
| `uv run aoc new 3`      | Set up day 3                      |
| `uv run aoc run 3`      | Run day 3                         |
| `uv run aoc run -e`     | Run only the examples             |
| `uv run aoc run -i`     | Skip the examples, run only your input |
| `uv run aoc run -p 2`   | Run only part 2                   |
| `uv run aoc run 6 -p 2 -i` | Only part 2 of day 6, input only |
| `uv run aoc new 3 -y 2025` | Work on another year           |

If an example fails, the real input is skipped for that part.

## Automatic input download (optional, one-time setup)

1. Log in at <https://adventofcode.com>.
2. Open the browser dev tools (F12), then Storage / Application > Cookies.
3. Copy the value of the `session` cookie into a file named `.session` in this
   folder. It is git-ignored. Treat it like a password.

Without it, `aoc new` creates an empty file in `2026/data/` for you to paste into.

## Layout

```
2026/day01.py            your solutions
2026/data/day01.txt      your inputs (git-ignored)
2026/data/day01_example.txt    examples (git-ignored; day01_example2.txt if part 2 differs)
src/advent_of_code/      the aoc command and the template for new days
```
