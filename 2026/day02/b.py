#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from collections import Counter
from collections import deque
from dataclasses import dataclass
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
def solver(data):
    waypoints = list("roygbv")
    farthestDistance = len(waypoints)
    distance = 0
    buckets = Counter(list(data))
    waypoints.append(waypoints.pop(0))
    waypoints.reverse()

    while sum(buckets.values()) > 0:
        # if "current" color has more waypoints
        if buckets[ waypoints[0] ] > 0:
            # add one "longest distance" measure to total distance
            distance += farthestDistance
        else:
            # "current" waypoint has been expended
            # let's go on to the next farthest waypoint color
            # and make that "current"
            waypoints.pop(0)

            # this is naïve and assumes that all buckets have
            # at least one character in it
            # since we went from e.g. "r" to "v"
            # we didn't jump 6 steps, but only 5
            # next iteration we will either jump from "v" to "v" (6)
            # or from "v" to "b" (6-1)
            distance += farthestDistance - 1

        # and remove one "current" waypoint from the bucket
        buckets[ waypoints[0] ] -= 1

    return distance


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": list("vrvbvg")}, expected=33),
        Testcase(id=2, func=solver, kwargs={"data": list("groovyyoyo")}, expected=55),
        Testcase(id=3, func=solver, kwargs={"data": list("roygbvroygbvroygbv")}, expected=103),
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
