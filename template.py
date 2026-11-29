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
            return [line.strip() for line in fh.readlines()]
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


# TODO: rename me
@monitor
def helper_a(data):
    # TODO: implement me
    return not data


# TODO: rename me
@monitor
def helper_b(data):
    # TODO: implement me
    return not data


def a_tests() -> list[TestResult]:
    logger.setLevel(logging.DEBUG)
    tests: list[Testcase] = [
        Testcase(id="A1", func=helper_a, kwargs={"data": True}, expected=False),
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
        Testcase(id="B1", func=helper_b, kwargs={"data": True}, expected=False),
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
    return False  # TODO: remove me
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
