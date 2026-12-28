# A 21-clue Sudoku that makes the bot place 1079342 digits

Puzzle (row by row, `.` = blank), the same string as line 1 of `submission/puzzle.txt` and the `puzzle` input of the
`bot` check in `submission/submission.json`:

```
....2..1..78..5...............5..32..3....1.8..4.9....1......9...98.3..1.....14..
```

As a grid:

```
....2..1.
.78..5...
.........
...5..32.
.3....1.8
..4.9....
1......9.
..98.3..1
.....14..
```

## Description

The puzzle has 21 clues; no two equal clues share a row, column or 3x3 box. It was found by a computer search
(stochastic local search / simulated annealing over clue sets, digit relabellings and validity-preserving row, column,
band and stack permutations), using an exact C re-implementation of the bot's rules from `checkers/bot.py`
(fewest-candidates cell, ties to the lowest index, candidates in increasing order, chronological backtracking, a
placement counted for every digit written). The search objective was the number of placements before the bot's first
complete grid, subject to the puzzle having exactly one solution with the checker's uniqueness search staying under
5,000,000 placements.

## Validity and score

Uniqueness and the score are established by the protected checker, not by this proof. Running
`checkers/bot.py` on this puzzle returns `passed: true`, `clues: 21`, `placements: 1079342`, `capped: false`.
The claimed score is therefore 1079342 placements, exactly the `placements` field of the passing `bot` check.
