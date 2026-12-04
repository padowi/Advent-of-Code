#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from collections import Counter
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
def parseInput() -> str:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            # XXX: Change as needed
            return [line.strip() for line in fh.readlines()][0]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


directionDeltaMap = {
    '^': ( 0,  1),
    '<': (-1,  0),
    'v': ( 0, -1),
    '>': ( 1,  0)
}


@monitor
def init_graph(data: str) -> Counter:
    graph = Counter()
    pos = (0, 0)
    graph[pos] += 1
    for char in data:
        dx, dy = directionDeltaMap[char]
        x, y = pos
        pos = (x+dx, y+dy)
        graph[pos] += 1

    return graph


@monitor
def solver(data):
    graph = init_graph(data)
    return len(graph.keys())


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": '>'}, expected=2),
        Testcase(id=2, func=solver, kwargs={"data": '^>v<'}, expected=4),
        Testcase(id=2, func=solver, kwargs={"data": '^v^v^v^v^v'}, expected=2),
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
