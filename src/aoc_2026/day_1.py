import os
import operator
from functools import reduce


def read_to_dict():
    file = open(os.path.join("inputs/day-1.txt"), "r")
    d = dict()
    for line in file:
        i = int(line.strip())
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    file.close()
    return d


def get_result(reversed=True):
    d = read_to_dict()
    s = sorted(d.items(), key=lambda x: x[1], reverse=reversed)
    return reduce(operator.mul, map(lambda x: x[0], s[:3]))


def part1():
    print(get_result())


def part2():
    print(get_result(False))
