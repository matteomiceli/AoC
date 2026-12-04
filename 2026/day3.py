from utils import get_lines

lines = get_lines(3)

MAX_Y = len(lines)
MAX_X = len(lines[0])

def _get_point_at(x, y):
    if x >= MAX_X: 
        return None
    if y >= MAX_Y: 
        return None
    return lines[y][x]


def part1():
    square_count = 0
    squares = {}
    for y in range(len(lines)):
        for x in range(len(lines[y])):
            point = _get_point_at(x, y)
            if point == "#":
                # find next corner
                for i in range(1, len(lines[y])):
                    # inc by 1 since start is exclusive
                    next = i + x
                    if next >= len(lines[y]):
                        continue
                    if _get_point_at(next, y) == "#":
                        # get dist between
                        side_len = next - x
                        # check if points exist at each bottom corner
                        maybe_bot_r = _get_point_at(next, y + side_len)
                        maybe_bot_l = _get_point_at(x, y + side_len)
                        if maybe_bot_r == "#" and maybe_bot_l == "#":
                            square_count += 1
                            squares[square_count] = {"tl": [x, y], "tr": [next, y], "br": [next, y + side_len], "bl": [x, y + side_len]}
    print(squares)
    print(square_count)
            



part1()
