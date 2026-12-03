#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from itertools import combinations # [(AB), (AC), (BC)]
from pathlib import Path
# }}}

# {{{ # potential imports
# import collections
# import json
# import queue
# import re
# import string

# from collections import defaultdict
# from collections import deque
# from collections import Counter
# from copy import deepcopy
# from dataclasses import field
# from heapq import nsmallest
# from itertools import combinations # [(AB), (AC), (BC)]
# from itertools import permutations # [(AB), (AC), (BA), (BC), (CA), (CB)]
# from itertools import cycle
# from itertools import pairwise
# from itertools import product
# from math import prod

# from sympy import Symbol
# from sympy import Eq
# from sympy.solvers import solve
# }}}

# {{{ # infrastructure
# {{{ # logging setup
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s.%(msecs)03d - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)
# }}}

# {{{ # dataclasses
@dataclass(frozen=True)
class TestResult:
    passed: bool
    expected: object
    actual: object


@dataclass(frozen=True)
class Testcase:
    id: int
    func: Callable[..., object]
    kwargs: dict[str, object]
    expected: object

    def run(self) -> TestResult:
        actual = self.func(**self.kwargs)
        result = TestResult(
            passed=actual == self.expected, expected=self.expected, actual=actual
        )

        if result.passed:
            logger.info(f"Executed Testcase #{self.id}, result: {result}")
        else:
            logger.error(f"Executed Testcase #{self.id}, result: {result}")

        return result
# }}}

# {{{ # decorator function
def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.debug(f"Enter {func_name} with {args} and {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Exit {func_name} with {result=}")
        return result

    return wrapper
# }}}
# }}}

@monitor
def parseInput() -> list[str]:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            return [line.strip() for line in fh.readlines()]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def make_grid(data: list[str]) -> dict:
    grid = dict()

    for y, row in enumerate(data):
        grid[y] = dict()
        for x, char in enumerate(row):
            grid[(x, y)] = char

    return grid


def forms_square(c1: tuple, c2: tuple, grid: dict) -> bool:
    x1,y1 = c1
    x2,y2 = c2

    if x1 == x2:
        # in same column, figure out dy, use that as dx
        low = min(x1, x2)
        high = max(x1, x2)
        dy = high - low
        return all(
            [
                grid.get((x1 - dy, y1), ".") == "#",
                grid.get((x1 + dy, y1), ".") == "#",
                grid.get((x1 - dy, y2), ".") == "#",
                grid.get((x1 + dy, y2), ".") == "#",
            ]
        )
    elif y1 == y2:
        # in same row, figure out dx, use that as dy
        low = min(y1, y2)
        high = max(y1, y2)
        dx = high - low
        return all(
            [
                grid.get((x1, y1 - dx), ".") == "#",
                grid.get((x1, y1 + dx), ".") == "#",
                grid.get((x2, y2 - dx), ".") == "#",
                grid.get((x2, y2 + dx), ".") == "#",
            ]
        )
    else:
        # diagonal pairing, neither x, nor y are the same
        # but this is nice! only two additional coordinates to check!
        return all(
            [
                grid.get( (x1, y2), "." ) == "#",
                grid.get( (x2, y1), "." ) == "#",
            ]
        )


@monitor
def solver(data):
    # primary idea: we have SQUARES!
    # so for each row, find coordinate-pairs containing "#"
    # the distance between them (dx) shall also be the dy distance
    # of rows. if there are no # on those coordinates, it ain't a 
    # square
    grid = make_grid(data)

    height = len(data)
    width = len(data[0])

    squareCoords = list()
    for y in range(height):
        for x in range(width):
            if grid.get((x, y), '.') == "#":
                squareCoords.append( (x, y) )

    numSquares = 0
    for (c1, c2) in combinations(squareCoords, r=2):
        if forms_square(c1, c2, grid):
            numSquares += 1

    # this currently doesn't work, because we are counting the same squares
    # multiple times, we may need to rethink this, possibly even cache all the
    # calculated/identified actual squares, so that we can add it to a skiplist

    return numSquares


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": [ list("#...#"), list("....."), list("....."), list("....."), list("#...#"), ]}, expected=1),
        Testcase(id=2, func=solver, kwargs={"data": [ list(".#..#"), list("....."), list("....."), list(".#..#"), list("....."), ]}, expected=1),
        Testcase(id=3, func=solver, kwargs={"data": [ list("....."), list("....."), list(".##.."), list(".##.."), list("....."), ]}, expected=1),
        Testcase(id=4, func=solver, kwargs={"data": [ list("#.###"), list(".##.#"), list("##.##"), list(".#.#."), list(".##.#"), ]}, expected=1),

        Testcase(id=5, func=solver, kwargs={"data": [ list("#..#"), list(".##."), list(".##."), list("#..#"), ]}, expected=2),
        Testcase(id=6, func=solver, kwargs={"data": [ list("#...#"), list("....."), list("..#.#"), list("....."), list("#.#.#"), ]}, expected=2),
        Testcase(id=7, func=solver, kwargs={"data": [ list("#...#.."), list("......."), list("..#...#"), list("......."), list("#...#.."), list("......."), list("..#...#"), ]}, expected=2),
        Testcase(id=8, func=solver, kwargs={"data": [ list(".##.."), list(".##.#"), list("....."), list("#.##."), list("..##."), ]}, expected=2),

        Testcase(id=9, func=solver, kwargs={"data": [ list("#.#.#"), list("....."), list("#.#.#"), list("....."), list("#.#.#"), ]}, expected=5),

        Testcase(id=9, func=solver, kwargs={"data": [ list("#####"), list("#####"), list("#####"), list("#####"), list("#####"), ]}, expected=30),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    return results


# {{{ # plumbing
# {{{ # main()
@monitor
def main(puzzleInput) -> object:
    testResults = run_tests()
    if not all([result.passed for result in testResults]):
        logger.error(testResults)
        return False

    # going live, switch off debug logging
    logger.setLevel(logging.INFO)
    logger.info("All tests passed!")
    result = solver(puzzleInput)
    return result
# }}}

# {{{ # entrypoint
if __name__ == "__main__":
    logger.info(f"Derived answer: {main(parseInput())}")
# }}}
# }}}

# vim: set filetype=python foldmethod=marker expandtab shiftwidth=4 softtabstop=4 tabstop=4:
