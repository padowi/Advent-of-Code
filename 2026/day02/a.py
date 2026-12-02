#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from collections import deque
from pathlib import Path
# }}}

# {{{ # potential imports
# import collections
# import json
# import queue
# import re
# import string

# from collections import defaultdict
# from collections import Counter
# from copy import deepcopy
# from dataclasses import field
# from heapq import nsmallest
# from itertools import combinations # [(AB), (AC), (BC)]
# from itertools import permutations # [(AB), (AC), (BA), (BC), (CA), (CB)]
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
def parseInput() -> list:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            # XXX: Change as needed
            line = fh.readline()
            line = line.strip()
            waypoints = list(line)
            return waypoints
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def distanceMapper(waypoints: list[str]) -> dict:
    d = deque(waypoints)
    numColors = len(waypoints)
    colors = waypoints[:]

    mapping = dict()

    for color in colors:
        while d[0] != color:
            d.rotate(-1)

        mapping[color] = dict()
        ctr = 1

        while not len(mapping[color]) == numWaypoints - 1:
            # TODO: continue here
            ...


    return mapping

@monitor
def solver(data):
    # we have an ordered list of waypoints
    waypoints = list("roygbv")
    # we have an input, telling us what the next waypoint is
    current = "r"

    distance = 0

    while data:
        wp = data.pop(0)
        # how far between `current` and `wp` in the `waypoints` list?


    return not data


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": True}, expected=False),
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
