import datetime
import os
import shutil
import sys

from pathlib import Path

def main(date: str|None = None):
    """
    (optional) `date` should be formatted as YYYY-MM-DD
    """
    if date:
        puzzleDate = datetime.date.fromisoformat(date)
    else:
        puzzleDate = datetime.date.today()

    if puzzleDate.month == 12 and puzzleDate.day in range(1, 12):
        puzzlePath = Path(".") / f"{puzzleDate.year}" / f"day{puzzleDate.day:02}"
        templatePath = Path("./template.py")

        if not puzzlePath.exists():
            os.makedirs(puzzlePath)

        if not (puzzlePath / 'script.py').exists():
            shutil.copy(templatePath, puzzlePath / 'script.py')
    else:
        raise RuntimeError(f"The date ({puzzleDate}) is not an AoC puzzle day!")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        main(sys.argv[1])
    else:
        main()
