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


def has_three_vowels(word: str) -> bool:
    vowels = list("aeiou")
    return sum([ word.count(vowel) for vowel in vowels ]) >= 3


def has_two_consequtive_letters(word: str) -> bool:
    for c1, c2 in pairwise(word):
        if c1 == c2:
            return True

    return False


def has_no_bad_strings(word: str) -> bool:
    badList = [ "ab", "cd", "pq", "xy" ]
    for bad in badList:
        if bad in word:
            return False

    return True


@monitor
def solver(data):
    numGood = 0
    for word in data:
        if not has_three_vowels(word):
            continue

        if not has_two_consequtive_letters(word):
            continue

        if not has_no_bad_strings(word):
            continue

        numGood += 1

    return numGood


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": ["ugknbfddgicrmopn"]}, expected=1),
        Testcase(id=2, func=solver, kwargs={"data": ["aaa"]}, expected=1),

        Testcase(id=3, func=solver, kwargs={"data": ["jchzalrnumimnmhp"]}, expected=0),
        Testcase(id=4, func=solver, kwargs={"data": ["haegwjzuvuyypxyu"]}, expected=0),
        Testcase(id=5, func=solver, kwargs={"data": ["dvszwmarrgswjxmb"]}, expected=0),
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
