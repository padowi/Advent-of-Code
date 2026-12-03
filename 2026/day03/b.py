#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from itertools import combinations # [(AB), (AC), (BC)]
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


def parseInput() -> list[str]:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            return [line.strip() for line in fh.readlines()]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def get_points(data: list[str]) -> frozenset[tuple[int, int]]:
    points: frozenset[tuple[int, int]] = frozenset({
        (x, y)
        for y, row in enumerate(data)
        for x, char in enumerate(row)
        if char == "#"
    })
    return points


@monitor
def derive_squares(c1: tuple, c2: tuple) -> list[frozenset]:
    squares = list()
    x1, y1 = c1
    x2, y2 = c2

    dx = x2 - x1
    dy = y2 - y1

    squares.append( frozenset({c1, c2, (x2 - dy, y2 + dx), (x1 - dy, y1 + dx) }) )
    squares.append( frozenset({c1, c2, (x2 + dy, y2 - dx), (x1 + dy, y1 - dx) }) )

    return squares


@monitor
@functools.cache
def valid_square(square: frozenset, points: frozenset[tuple[int, int]]) -> bool:
    if len(square) != 4:
        return False

    return all([ c in points for c in square ])


@monitor
def solver(data):
    # primary idea: we have SQUARES!
    # so for each row, find coordinate-pairs containing "#"
    # the distance between them (dx) shall also be the dy distance
    # of rows. if there are no # on those coordinates, it ain't a 
    # square
    points: frozenset[tuple[int, int]] = get_points(data)

    squares = set()
    for (c1, c2) in combinations(points, r=2):
        for square in derive_squares(c1, c2):
            if square in squares:
                continue
            if valid_square(square, points):
                squares.add(square)
        
    return len(squares)


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": [ list("#...#"), list("....."), list("....."), list("....."), list("#...#"), ]}, expected=1),
        Testcase(id=2, func=solver, kwargs={"data": [ list(".#..."), list("....#"), list("....."), list("#...."), list("...#."), ]}, expected=1),
        Testcase(id=3, func=solver, kwargs={"data": [ list("..#.."), list("....."), list("#...#"), list("....."), list("..#.."), ]}, expected=1),
        Testcase(id=4, func=solver, kwargs={"data": [ list("....#.."), list("......."), list("#......"), list("......."), list("......#"), list("......."), list("..#...."), ]}, expected=1),

        Testcase(id=5, func=solver, kwargs={"data": [ list("#..#..#"), list("......."), list("......."), list("#..#..#"), list("......."), list("......."), list("#..#..#"), ]}, expected=6),
        Testcase(id=6, func=solver, kwargs={"data": [ list("..#...."), list("....#.."), list(".#....#"), list("...#..."), list("#....#."), list("..#...."), list("....#.."), ]}, expected=6),

        Testcase(id=7, func=solver, kwargs={"data": [ list("#.###"), list(".##.#"), list("##.##"), list(".#.#."), list(".##.#"), ]}, expected=5),

        Testcase(id=8, func=solver, kwargs={"data": [ list("#######"), list("#######"), list("#######"), list("#######"), list("#######"), list("#######"), list("#######"), ]}, expected=196),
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
    testResults = run_tests(debugTests=[1], haltOnFail=True)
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
