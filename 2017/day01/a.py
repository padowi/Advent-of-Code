#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from pprint import pprint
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


@dataclass(frozen=True)
class Data:
    content: object
# }}}

# {{{ # decorator function
def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.debug(f"Enter <{func_name}> with <{args=}> and <{kwargs=}>")
        result = func(*args, **kwargs)
        logger.debug(f"Exit <{func_name}> with <{result=}>")
        return result

    return wrapper
# }}}
# }}}

@monitor
def parseInput() -> Data:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            line = fh.readline()
            return Data(content=[ int(i) for i in line.strip() ])
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def solver(data: Data):
    # uglyhack that the list is circular
    uglyhack = data.content[:]
    uglyhack.append(uglyhack[0])
    result = 0

    for (i1, i2) in pairwise(uglyhack):
        if i1 == i2:
            result += i1

    return result


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": Data(content=[1,1,2,2])}, expected=3),
        Testcase(id=2, func=solver, kwargs={"data": Data(content=[1,1,1,1])}, expected=4),
        Testcase(id=3, func=solver, kwargs={"data": Data(content=[1,2,3,4])}, expected=0),
        Testcase(id=4, func=solver, kwargs={"data": Data(content=[9,1,2,1,2,1,2,9])}, expected=9),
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
def main(puzzleInput: Data) -> object:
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
