#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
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
from itertools import cycle
# from itertools import pairwise
# from itertools import product
# from math import prod

# from sympy import Symbol
# from sympy import Eq
# from sympy.solvers import solve

logging.basicConfig(
    level=logging.DEBUG,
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


def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.debug(f"Enter {func_name} with {args} and {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Exit {func_name} with {result=}")
        return result

    return wrapper


@monitor
def parseInput() -> list[int]:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            return [int(line.strip()) for line in fh.readlines()]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def helper_a(data):
    return sum(data)


@monitor
def helper_b(data):
    seen = set()
    curFreq = 0
    seen.add(curFreq)

    circularList = cycle(data)

    for modifier in circularList:
        newFreq = curFreq + modifier
        if newFreq in seen:
            return newFreq
        seen.add(newFreq)
        curFreq = newFreq


def a_tests() -> list[TestResult]:
    logger.setLevel(logging.DEBUG)
    tests: list[Testcase] = [
        Testcase(id="A1", func=helper_a, kwargs={"data": [1, 1, 1]}, expected=3),
        Testcase(id="A2", func=helper_a, kwargs={"data": [1, 1, -2]}, expected=0),
        Testcase(id="A3", func=helper_a, kwargs={"data": [-1, -2, -3]}, expected=-6),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    logger.setLevel(logging.INFO)
    return results


def b_tests() -> list[TestResult]:
    logger.setLevel(logging.DEBUG)
    tests: list[Testcase] = [
        Testcase(id="B1", func=helper_b, kwargs={"data": [1, -1]}, expected=0),
        Testcase(id="B2", func=helper_b, kwargs={"data": [3, 3, 4, -2, -4]}, expected=10),
        Testcase(id="B3", func=helper_b, kwargs={"data": [-6, 3, 8, 5, -6]}, expected=5),
        Testcase(id="B4", func=helper_b, kwargs={"data": [7, 7, -2, -7, -4]}, expected=14),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    logger.setLevel(logging.INFO)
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
