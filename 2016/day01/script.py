#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from pprint import pprint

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

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s.%(msecs)03d - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


@dataclass
class TestResult:
    passed: bool
    expected: object
    actual: object


@dataclass
class Testcase:
    id: str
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


def parseInput() -> list:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            return [line.strip() for line in fh.readlines()][0].split(", ")
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.debug(f"Enter {func_name} with {args} and {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Exit {func_name} with {result=}")
        return result

    return wrapper


class Heading(Enum):
    NORTH = (0, 1)
    WEST = (-1, 0)
    SOUTH = (0, -1)
    EAST = (1, 0)


lookupFacingTurn: dict = {
    Heading.NORTH: { 'L': Heading.WEST, 'R': Heading.EAST },
    Heading.WEST: { 'L': Heading.SOUTH, 'R': Heading.NORTH },
    Heading.SOUTH: { 'L': Heading.EAST, 'R': Heading.WEST },
    Heading.EAST: { 'L': Heading.NORTH, 'R': Heading.SOUTH },
}


@dataclass
class State:
    x: int
    y: int
    facing: Heading


@monitor
def update_position(position: State, instruction: str) -> None:
    # pick apart instruction
    turnDirection = instruction[0]
    numBlocks = int(instruction[1:])
    
    # turn to new heading
    position.facing = lookupFacingTurn[position.facing][turnDirection]

    # for each block in that direction, apply the position.facing.value (delta) to
    # our x, y position pair
    for _ in range(numBlocks):
        x, y = position.facing.value
        position.x += x
        position.y += y


@monitor
def update_position2(position: State, instruction: str, visited: set) -> None:
    # pick apart instruction
    turnDirection = instruction[0]
    numBlocks = int(instruction[1:])
    
    # turn to new heading
    position.facing = lookupFacingTurn[position.facing][turnDirection]

    # for each block in that direction, apply the position.facing.value (delta) to
    # our x, y position pair
    for _ in range(numBlocks):
        dx, dy = position.facing.value

        newX = position.x + dx
        newY = position.y + dy

        position.x = newX
        position.y = newY

        if (newX, newY) in visited:
            raise StopIteration
        else:
            visited.add( (newX, newY) )


@monitor
def helper_a(data):
    position = State(0, 0, Heading.NORTH)
    for instruction in data:
        update_position(position, instruction)

    return abs(position.x) + abs(position.y)


@monitor
def helper_b(data):
    position = State(0, 0, Heading.NORTH)
    visited = set()
    visited.add( (position.x, position.y) )

    for instruction in data:
        try:
            update_position2(position, instruction, visited)
        except StopIteration:
            break
    return abs(position.x) + abs(position.y)



def a_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="A1", func=helper_a, kwargs={"data": ["R2", "L3"]}, expected=5),
        Testcase(id="A2", func=helper_a, kwargs={"data": ["R2", "R2", "R2"]}, expected=2),
        Testcase(id="A3", func=helper_a, kwargs={"data": ["R5", "L5", "R5", "R3"]}, expected=12),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    return results


def b_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="B1", func=helper_b, kwargs={"data": ["R8", "R4", "R4", "R8"]}, expected=4),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    return results


@monitor
def a(puzzleInput) -> object:
    testResults = a_tests()
    if not all([result.passed for result in testResults]):
        logger.error(testResults)
        return False

    result = helper_a(puzzleInput)
    return result


@monitor
def b(puzzleInput) -> object:
    testResults = b_tests()
    if not all([result.passed for result in testResults]):
        logger.error(testResults)
        return False

    result = helper_b(puzzleInput)
    return result


if __name__ == "__main__":
    puzzleInput = parseInput()
    results = {
        "a": a(puzzleInput),
        "b": b(puzzleInput)
    }
    pprint(results)

# vim: set filetype=python foldmethod=marker expandtab shiftwidth=4 softtabstop=4 tabstop=4:
