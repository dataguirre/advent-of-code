# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 91
EXPECTED2 = 196


def parse(data: str) -> list[str]:
    return data.splitlines()


def is_tree(lines, row, col):
    try:
        return lines[row][col] == "#"
    except:
        return False


# For part 1
def is_square(lines, row, col, offset):
    tree = is_tree(lines, row, col)
    tree_down = is_tree(lines, row + offset, col)
    tree_diag = is_tree(lines, row + offset, col + offset)
    tree_right = is_tree(lines, row, col + offset)
    return tree and tree_right and tree_diag and tree_down


# For part 2, just the rotaition until offset, then it is the same square...
def is_square_any_rot(lines, row, col, offset):
    squares_in_any_rot = 0
    for rot in range(offset):
        tree = is_tree(lines, row, col + rot)
        tree_down = is_tree(lines, row + offset - rot, col)
        tree_diag = is_tree(lines, row + offset, col + offset - rot)
        tree_right = is_tree(lines, row + rot, col + offset)
        squares_in_any_rot += tree and tree_right and tree_diag and tree_down
    return squares_in_any_rot


# Time spent: 23m (O(inf) xd)
def part1(data: str, fn_count_squares=is_square):
    lines = parse(data)
    squares = 0
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if lines[row][col] == ".":
                continue
            for offset in range(1, len(lines[0])):
                squares += fn_count_squares(lines, row, col, offset)
    return squares


# Time spent: 42m (O(inf) xd)
def part2(data: str):
    return part1(data, fn_count_squares=is_square_any_rot)
