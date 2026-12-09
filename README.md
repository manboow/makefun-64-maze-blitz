[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/manboow/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/manboow/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[Built for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz Solver

A fast Python 3.13 (standard library only) exact shortest-path solver for batches of 2D grid mazes, built for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

## What it does

`main.py` reads a batch of mazes and outputs, per maze, the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

Input format: first line `T` (1..64). Each maze starts with `R C` (2 <= R, C <= 120), followed by `R` lines of `C` characters: `.` open, `#` wall, `S` start, `E` exit.

Interfaces (both supported):
- file mode (used by the grader): reads `/input/<id>.in`, writes `/output/<id>.out`
- pipe mode (public sample): reads stdin, writes stdout

## How it works

Bitset BFS: the whole grid is packed into one Python `int`, so each BFS layer is a handful of C-speed bigint shifts/masks instead of per-cell Python work.
For long thin corridors (where BFS needs thousands of layers), it switches to an A* search with a Manhattan heuristic, which follows the corridor directly.

## Run the sample

```bash
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```

## License

MIT
