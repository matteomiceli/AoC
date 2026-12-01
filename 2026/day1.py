from utils import get_lines

ids = get_lines(1)

def _ids_by_freq():
    frequency = {}
    for id in ids:
        if frequency.get(id):
            frequency[id] += 1
        else: 
            frequency[id] = 1
            
    ids_by_frequency = sorted(frequency.items(), key=lambda item: item[1], reverse=True)
    return ids_by_frequency


def part_1():
    ids_by_frequency = _ids_by_freq()
    top_ids = ids_by_frequency[0:3]

    factor = 1
    for [num, _] in top_ids:
        factor *= int(num)

    print(factor)


def part_2():
    ids_by_frequency = _ids_by_freq()
    bottom_ids = ids_by_frequency[len(ids_by_frequency) - 3 : len(ids_by_frequency)]

    factor = 1
    for [num, _] in bottom_ids:
        factor *= int(num)

    print(factor)
    

part_2()
