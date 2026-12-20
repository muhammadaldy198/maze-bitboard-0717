# Maze Shortest Path

Bitboard wavefront solver for the make.fun maze bounty: 2D mazes expand as
integer bitboards, a full wall row between start and goal short-circuits
no-path cases, and single row/column mazes use a level frontier.

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muhammadaldy198/maze-bitboard-0717/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muhammadaldy198/maze-bitboard-0717/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Run: `python3 main.py` reads `/input/*.in` (or `MAKEFUN_INPUT_DIR`) and
writes matching `/output/*.out` files (or `MAKEFUN_OUTPUT_DIR`).
