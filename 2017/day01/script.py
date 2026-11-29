#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

import functools
import logging
import sys

from collections import deque
from collections.abc import Callable
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from pprint import pprint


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


def parseInput() -> list[int]:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            line = fh.readline()
            return [ int(i) for i in line.strip() ]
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


@monitor
def helper_a(data):
    # uglyhack that the list is circular
    uglyhack = data[:]
    uglyhack.append(uglyhack[0])
    result = 0

    for (i1, i2) in pairwise(uglyhack):
        if i1 == i2:
            result += i1

    return result


@monitor
def helper_b(data):
    d = deque(data)
    halfway = len(d) // 2
    result = 0

    for _ in range(len(d)):
        logger.debug("iteration in forloop")
        i1 = d[0]
        d.rotate(halfway)
        i2 = d[0]
        d.rotate(halfway)
        d.rotate(1)
        if i1 == i2:
            result += i1

    return result


def a_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="A1", func=helper_a, kwargs={"data": [1,1,2,2]}, expected=3),
        Testcase(id="A2", func=helper_a, kwargs={"data": [1,1,1,1]}, expected=4),
        Testcase(id="A3", func=helper_a, kwargs={"data": [1,2,3,4]}, expected=0),
        Testcase(id="A4", func=helper_a, kwargs={"data": [9,1,2,1,2,1,2,9]}, expected=9),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    return results


def b_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="B1", func=helper_b, kwargs={"data": [1,2,1,2]}, expected=6),
        Testcase(id="B2", func=helper_b, kwargs={"data": [1,2,2,1]}, expected=0),
        Testcase(id="B3", func=helper_b, kwargs={"data": [1,2,3,4,2,5]}, expected=4),
        Testcase(id="B4", func=helper_b, kwargs={"data": [1,2,3,1,2,3]}, expected=12),
        Testcase(id="B5", func=helper_b, kwargs={"data": [1,2,1,3,1,4,1,5]}, expected=4),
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
