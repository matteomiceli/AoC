from utils import get_data
from functools import cmp_to_key

program = get_data(2)

waypoints = [
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
]

def _distance_to(pos: int, target: str) -> tuple[int, int]:
    distance = 0
    found = False
    pointer = pos 
    while not found:
        distance += 1
        # index rollover
        pointer = (pointer + 1) % len(waypoints)

        curr = waypoints[pointer]
        if curr == target:
            found = True 

    return (distance, pointer)

def part1(program_override = None):
    distance = 0
    roygbv_pos = 0
    for instruction in program_override or program:
        (dist_to, pos) = _distance_to(roygbv_pos, instruction)
        roygbv_pos = pos 
        distance += dist_to
    print(distance)
        
#part1()


            
max_dist_order = [
    "r",
    "v",
    "b",
    "g",
    "y",
    "o",
]
        
def part2():
    longest_program = sorted(program, key=lambda w: max_dist_order.index(w))
    part1("".join(longest_program))

        
part2()

