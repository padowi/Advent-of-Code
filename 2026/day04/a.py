#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # import
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from collections import defaultdict
from pathlib import Path
# }}}

# {{{ # infrastructure
# {{{ # logging setup
logging.basicConfig(
    level=logging.INFO,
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
            return [line.strip() for line in fh.readlines()]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def has_period(barcode: str, claimed_period: int) -> bool:
    groups = defaultdict(set)

    for idx, char in enumerate(barcode):
        # wildcards doesn't matter
        if char == '?':
            continue

        bucketId = idx % claimed_period
        logger.debug(f"{idx=} {char=} {bucketId=}")
        groups[bucketId].add(char)

    return all( len(bucket) == 1 for bucket in groups.values() )


@monitor
def calculate_instruction_count(barcode: str) -> int:
    colors = list("roybgv")
    baseblocks = { char for char in barcode if char in colors }
    numBaseblocks = len(baseblocks)

    if numBaseblocks == 0 or numBaseblocks == 1:
        return 1
    
    instructions = numBaseblocks

    while not has_period(barcode, instructions):
        instructions += 1

        if instructions > len(barcode):
            # let's not loop forever...
            logger.error(f"Failed to find a solution for {barcode=}")
            return len(barcode)

    return instructions



@monitor
def solver(data):
    instructionCount = 0

    for barcode in data:
        instructionCount += calculate_instruction_count(barcode)

    return instructionCount


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": [ "rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???", ]}, expected=16),
        Testcase(id=2, func=calculate_instruction_count, kwargs={"barcode": "rgbrgbrgbr"}, expected=3),
        Testcase(id=3, func=calculate_instruction_count, kwargs={"barcode": "?rv"}, expected=2),
        Testcase(id=4, func=calculate_instruction_count, kwargs={"barcode": "o??v???y"}, expected=5),
        Testcase(id=5, func=calculate_instruction_count, kwargs={"barcode": "??bg?v??"}, expected=4),
        Testcase(id=6, func=calculate_instruction_count, kwargs={"barcode": "??b??????"}, expected=1),
        Testcase(id=7, func=calculate_instruction_count, kwargs={"barcode": "???"}, expected=1),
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
    testResults = run_tests(debugTests=[])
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
