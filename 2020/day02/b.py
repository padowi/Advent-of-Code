#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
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
    level=logging.WARNING,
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
    id: int


@dataclass(frozen=True)
class Testcase:
    id: int
    func: Callable[..., object]
    kwargs: dict[str, object]
    expected: object

    def run(self) -> TestResult:
        actual = self.func(**self.kwargs)
        result = TestResult(
            passed=actual == self.expected, expected=self.expected, actual=actual, id=self.id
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
def parseInput() -> list:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            # XXX: Change as needed
            return [line.strip() for line in fh.readlines()]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def solver(data):
    result = 0
    for line in data:
        policy, password = line.split(':')
        rng, char = policy.split(' ')
        chPos1, chPos2 = rng.split('-')
        chPos1 = int(chPos1) - 1
        chPos2 = int(chPos2) - 1
        password = password.strip()

        charAtPos1 = password[chPos1]
        charAtPos2 = password[chPos2]

        if charAtPos1 == charAtPos2:
            continue

        if charAtPos1 == char or charAtPos2 == char:
            result += 1

    return result


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
            Testcase(id=1, func=solver, kwargs={"data": [ "2-3 f: efd", "1-3 a: abcde", "1-3 b: cdefg", "2-9 c: ccccccccc", ]}, expected=2),
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        if debugTests and testCase.id in debugTests:
            logger.setLevel(logging.DEBUG)

        result = testCase.run()
        results.append(result)

        if debugTests and testCase.id in debugTests:
            logger.setLevel(logging.INFO)

        if haltOnFail and not result.passed:
            sys.exit(1)

    return results


# {{{ # plumbing
# {{{ # main()
@monitor
def main(puzzleInput) -> object:
    testResults = run_tests()
    if not all([result.passed for result in testResults]):
        for tr in testResults:
            if tr.passed:
                logger.info(f"{tr}")
            else:
                logger.error(f"{tr}")
        return False

    # going live, switch off debug logging
    logger.setLevel(logging.INFO)
    logger.setLevel(logging.DEBUG)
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
