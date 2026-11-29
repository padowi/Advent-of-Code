#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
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


def parseInput() -> str:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            return [line.strip() for line in fh.readlines()][0]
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
def some_helper_function(data):
    return data.count("(") - data.count(")")


@monitor
def helper_b(data):
    floor = 0
    for idx, c in enumerate(data, start=1):
        floor += 1 if c == "(" else -1
        if floor < 0:
            return idx
    return None


def a_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="A1", func=some_helper_function, kwargs={"data": "(())"}, expected=0),
        Testcase(id="A2", func=some_helper_function, kwargs={"data": "()()"}, expected=0),

        Testcase(id="A3", func=some_helper_function, kwargs={"data": "((("}, expected=3),
        Testcase(id="A4", func=some_helper_function, kwargs={"data": "(()(()("}, expected=3),
        Testcase(id="A5", func=some_helper_function, kwargs={"data": "))((((("}, expected=3),

        Testcase(id="A6", func=some_helper_function, kwargs={"data": "())"}, expected=-1),
        Testcase(id="A7", func=some_helper_function, kwargs={"data": "))("}, expected=-1),

        Testcase(id="A8", func=some_helper_function, kwargs={"data": ")))"}, expected=-3),
        Testcase(id="A9", func=some_helper_function, kwargs={"data": ")())())"}, expected=-3),
        # XXX: Add more testcases here as needed...
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        result = testCase.run()
        results.append(result)

    return results


def b_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id="B1", func=helper_b, kwargs={"data": ")"}, expected=1),
        Testcase(id="B2", func=helper_b, kwargs={"data": "()())"}, expected=5),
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

    result = some_helper_function(puzzleInput)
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
