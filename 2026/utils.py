from pathlib import Path 

aoc_year_dir = Path(__file__).resolve().parent

def get_lines(day: int):
    with open(f"{aoc_year_dir}/data/day{day}.txt") as f:
       return [line.strip() for line in f.readlines()]

def get_data(day: int):
    with open(f"{aoc_year_dir}/data/day{day}.txt") as f:
        return f.read().strip()
