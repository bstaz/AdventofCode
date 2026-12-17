#!/usr/bin/env -S uv run
import logging
import sys

import rich_click as click
from rich import print

logging.basicConfig(
    format="%(asctime)s %(levelname)-8s %(filename)s:%(lineno)s in %(funcName)s: %(message)s",
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger()


class SolutionNotImplementedError(NotImplementedError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)
        logger.error(args[0])


class Grid:
    width: int = 0
    height: int = 0
    input: list[str]
    grid: list[list[int]]

    def __init__(self, input: list[str]) -> None:
        self.input = input
        self.height = len(input)
        self.width = len(input[0])
        self.__init_grid()

    def __init_grid(self) -> None:
        """Initialize grid with zeroes so we can access it by x,y, later"""
        self.grid = []
        for x in range(self.width):
            templist: list[int] = []
            for y in range(self.height):
                templist.append(1 if self.input[y][x] == "#" else 0)
            self.grid.append(templist)


def __load_input_from_file(inputfile: click.Path) -> list[str]:
    data = []
    with open(str(inputfile), "r") as f:
        data = f.read().splitlines()

    return data


def __parse_input(data: list[str]) -> Grid:
    grid: Grid = Grid(data)

    return grid


def __part_1(gamedata: Grid) -> int:
    # implement part one here
    for x, column in enumerate(gamedata.grid):
        if x == gamedata.height - 1:
            continue
        for y, cell in enumerate(column):
            if y == gamedata.width - 1:
                continue
            if cell:
                print(f"Found tree at {x},{y}...")
                print(f"checking {[i for i in range(x + 1, gamedata.width - 1)]}")
                # walk right
                for c in range(x + 1, gamedata.width - 1):
                    if gamedata.grid[c][y]:
                        # we have two top corners, see if bottom corners exist
                        print(f"\tFound tree at {c},{y}...")
                        distance = c - x - 1
                        if gamedata.grid[x][y + distance] and gamedata.grid[x + distance][y + distance]:
                            print(f"Found box!")
                            sys.exit(1)




    return 1


def __part_2(gamedata: Grid) -> int:
    # implement part two here
    raise NotImplementedError("Solution 2 is not yet implemented!")


@click.command(help="Run the solution for a part: 1|2")
@click.argument("index", type=int)
@click.argument(
    "inputfile", type=click.Path(exists=True, dir_okay=False, resolve_path=True)
)
@click.option("--debug", "-d", is_flag=True, default=False, help="Ouput debugging info")
def main(index: int, debug: bool, inputfile: click.Path):
    if debug:
        logger.setLevel(logging.DEBUG)
        logger.debug("Debugging enabled")
        logger.debug("Setting up Rich traceback handler...")
        from rich.traceback import install

        _ = install(show_locals=True)
        logger.debug(" ...Done.")

    rawdata = __load_input_from_file(inputfile)
    gamedata: Grid = __parse_input(rawdata)

    if index == 1:
        logger.info(">>> Solving for part 1")
        answer = __part_1(gamedata=gamedata)

    elif index == 2:
        logger.info(">>> Solving for part 2")
        answer = __part_2(gamedata=gamedata)

    else:
        logger.error("Invalid index; valid values are 1|2.")
        sys.exit(1)

    logger.info(f"Answer: {answer}")


if __name__ == "__main__":
    main()
