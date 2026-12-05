#!/usr/bin/env -S uv run

"""Advent of Code solution template"""

# {{{ # imports
import functools
import logging
import sys

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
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
def parseInput() -> str:
    filePath = Path(sys.argv[0]).parent / "input"
    if filePath.exists() and filePath.is_file():
        with open(filePath, "r") as fh:
            # XXX: Change as needed
            return [line.strip() for line in fh.readlines()][0]
    else:
        logger.error(f"{filePath} missing! Aborting...")
        sys.exit(1)


@monitor
def replace(state: int, src: str, dest: str) -> int:
    return int( str(state).replace(src, dest) )


@monitor
def octalize(state: int) -> int:
    return int( oct(state)[2:] )


@monitor
def divide(state: int, divisor: int) -> int:
    return int( state / divisor )


@monitor
def multiply(state: int, multiplier: int) -> int:
    return state * multiplier


@monitor
def backspace(state: int) -> int:
    if state < 10:
        return 0
    return int( str(state)[:-1] )


@monitor
def direct_assign(state: int, replacement: int) -> int:
    if state == 0:
        return replacement
    return int( str(state) + str(replacement) )


@monitor
def parse_keypad(data: str) -> dict:
    result = dict()
    components = data.split(" ")

    for c in components:
        stripped = c[1:-1] # get rid of '[' and ']'
        logger.debug(f"in loop with {c=} and {stripped=}")

        if '->' in c:
            logger.debug(f"In replacement with {c=}")
            action = partial(replace, src=stripped[0], dest=stripped[-1])
        elif 'oct' in c:
            logger.debug(f"In octalize with {c=}")
            action = partial(octalize)
        elif 'bksp' in c:
            logger.debug(f"In backspace with {c=}")
            action = partial(backspace)
        elif '/' in c:
            logger.debug(f"In divide with {c=}")
            action = partial(divide, divisor=int(stripped[1:]))
        elif '*' in c:
            logger.debug(f"In multiply with {c=}")
            action = partial(multiply, multiplier=int(stripped[1:]))
        else:
            logger.debug(f"In direct assign with {c=}")
            action = partial(direct_assign, replacement=int(stripped)) 

        result[stripped] = action
        logger.debug(f"Assigned {action=} to {stripped=}")

    return result


@dataclass
class Result:
    values: set

    @monitor
    def record(self, value):
        self.values.add(value)


@monitor
def solver(data):
    result = Result(set())
    state = 0

    keypad = parse_keypad(data)

    # right about here, now, this is starting to look more like a tree or something...
    for button1 in keypad.keys():
        logger.debug(f"Loop 1 with {button1=}")
        logger.debug(f"{keypad[button1]}")
        result.record( keypad[button1](state) )

        for button2 in keypad.keys():
            logger.debug(f"Loop 2 with {button1=}, {button2=}")
            tmpState = keypad[button1](state)
            result.record( keypad[button2](tmpState) )
            
            for button3 in keypad.keys():
                logger.debug(f"Loop 3 with {button1=}, {button2=}, {button3=}")
                tmpState1 = keypad[button1](state)
                tmpState2 = keypad[button2](tmpState1)
                result.record( keypad[button3](tmpState2) )

    return sum(result.values)


def run_tests(debugTests: list = [], haltOnFail: bool = False) -> list[TestResult]:
    tests: list[Testcase] = [
        Testcase(id=1, func=solver, kwargs={"data": "[9] [*9] [/2] [1->9] [oct] [bksp]"}, expected=4268),
        
        Testcase(id=2, func=replace, kwargs={"state": 0, "src": "1", "dest": "2"}, expected=0),
        Testcase(id=3, func=replace, kwargs={"state": 0, "src": "0", "dest": "2"}, expected=2),
        Testcase(id=4, func=replace, kwargs={"state": 11, "src": "1", "dest": "2"}, expected=22),
        Testcase(id=5, func=replace, kwargs={"state": 101, "src": "1", "dest": "8"}, expected=808),
        Testcase(id=6, func=replace, kwargs={"state": 0, "src": "0", "dest": "8"}, expected=8),

        Testcase(id=7, func=octalize, kwargs={"state": 0}, expected=0),
        Testcase(id=8, func=octalize, kwargs={"state": 123}, expected=173),
        Testcase(id=9, func=octalize, kwargs={"state": 173}, expected=255),

        Testcase(id=10, func=divide, kwargs={"state": 118, "divisor": 7}, expected=16),
        Testcase(id=11, func=divide, kwargs={"state": 16, "divisor": 7}, expected=2),

        Testcase(id=12, func=multiply, kwargs={"state": 0, "multiplier": 11}, expected=0),
        Testcase(id=13, func=multiply, kwargs={"state": 123, "multiplier": 11}, expected=1353),

        Testcase(id=14, func=backspace, kwargs={"state": 0}, expected=0),
        Testcase(id=15, func=backspace, kwargs={"state": 9}, expected=0),
        Testcase(id=16, func=backspace, kwargs={"state": 26}, expected=2),

        Testcase(id=17, func=direct_assign, kwargs={"state": 26, "replacement": 8}, expected=268),
        Testcase(id=18, func=direct_assign, kwargs={"state": 0, "replacement": 3}, expected=3),
        Testcase(id=19, func=direct_assign, kwargs={"state": 3, "replacement": 3}, expected=33),
    ]

    results: list[TestResult] = list()
    for testCase in tests:
        if debugTests and testCase.id in debugTests:
            logger.setLevel(logging.DEBUG)

        result = testCase.run()
        results.append(result)

        if debugTests and testCase.id in debugTests:
            logger.setLevel(logging.DEBUG)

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
