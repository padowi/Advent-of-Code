#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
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
            return Data(content=[line.strip() for line in fh.readlines()][0].split(", "))
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


class Heading(Enum):
    NORTH = (0, 1)
    WEST = (-1, 0)
    SOUTH = (0, -1)
    EAST = (1, 0)


lookupFacingTurn: dict = {
    Heading.NORTH: {"L": Heading.WEST, "R": Heading.EAST},
    Heading.WEST: {"L": Heading.SOUTH, "R": Heading.NORTH},
    Heading.SOUTH: {"L": Heading.EAST, "R": Heading.WEST},
    Heading.EAST: {"L": Heading.NORTH, "R": Heading.SOUTH},
}


@dataclass
class State:
    x: int
    y: int
    facing: Heading


@monitor
def update_position(position: State, instruction: str, visited: set) -> None:
    # pick apart instruction
    turnDirection = instruction[0]
    numBlocks = int(instruction[1:])

    # turn to new heading
    position.facing = lookupFacingTurn[position.facing][turnDirection]

    # for each block in that direction, apply the position.facing.value (delta) to
    # our x, y position pair
    for _ in range(numBlocks):
        dx, dy = position.facing.value

        newX = position.x + dx
        newY = position.y + dy

        position.x = newX
        position.y = newY

        if (newX, newY) in visited:
            raise StopIteration
        else:
            visited.add((newX, newY))


@monitor
def solver(data: Data):
    position = State(0, 0, Heading.NORTH)
    visited = set()
    visited.add((position.x, position.y))

    for instruction in data.content:
        try:
            update_position(position, instruction, visited)
        except StopIteration:
            break
    return abs(position.x) + abs(position.y)


def run_tests() -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": Data(content=["R8", "R4", "R4", "R8"])}, expected=4),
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
