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
            line = fh.readline()
            line = line.strip()
            waypoints = list(line)
            return waypoints
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def distance_a_to_b(fromColor: str, toColor: str, waypoints: list[str]) -> int:
    if fromColor == toColor:
        return len(waypoints)

    d = deque(waypoints)
    while not d[0] == fromColor:
        d.rotate(-1)

    ctr = 0
    while not d[0] == toColor:
        ctr += 1
        d.rotate(-1)

    return ctr


@monitor
def distance_mapper(waypoints: list[str]) -> dict:
    colors = waypoints[:]

    mapping = dict()

    for fromColor in colors:
        mapping[fromColor] = dict()

        for toColor in waypoints:
            mapping[fromColor][toColor] = distance_a_to_b(fromColor, toColor, waypoints)

    return mapping


@monitor
def solver(data):
    # we have an ordered list of waypoints
    waypoints = list("roygbv")
    # we have an input, telling us what the next waypoint is
    current = "r"

    distance = 0

    distanceMap = distance_mapper(waypoints)

    while data:
        wp = data.pop(0)
        distance += distanceMap[current][wp]
        current = wp

    return distance


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": list("roygbv")}, expected=11),
        Testcase(id=2, func=solver, kwargs={"data": list("vbgyor")}, expected=30),
        Testcase(id=3, func=solver, kwargs={"data": list("vvvvvv")}, expected=35),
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
