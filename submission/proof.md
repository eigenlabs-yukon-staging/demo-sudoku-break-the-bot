# A 17-clue Sudoku that keeps the bot busy past the 2,000,000 cap

Puzzle (row by row, `.` = blank), the same string as line 1 of `submission/puzzle.txt` and the `puzzle` input of the
`bot` check in `submission/submission.json`:

```
56.1...4....8..............3.1.4.....2......8......7..4.....53.7....8......2.....
```

As a grid:

```
56.1...4.
...8.....
.........
3.1.4....
.2......8
......7..
4.....53.
7....8...
...2.....
```

## Description

The puzzle has 17 clues; no two equal clues share a row, column or 3x3 box. It was found by searching a published
collection of 17-clue Sudoku puzzles (Gordon Royle's collection, Creative Commons Attribution 2.5; named here only for
attribution) with a re-implementation of the bot's rules. rules.md allows published puzzles and any search method; the
puzzle's origin plays no part in its validity, which the protected checker establishes.

Running the search routine of `checkers/bot.py` on this puzzle without a placement limit, the bot's complete search
tree has 2,063,822 placements, so the checker's uniqueness search finishes inside its 5,000,000 budget and finds
exactly one solution; the bot reaches its first (and only) complete grid after 2,053,641 placements, past the
checker's 2,000,000 cap.

## Validity and score

Uniqueness and the score are established by the protected checker, not by this proof. Running
`checkers/bot.py` on this puzzle returns `passed: true`, `clues: 17`, `placements: 2000000`, `capped: true`.
The claimed score is therefore 2000000 placements (the checker's cap of 2,000,000; it reports capped: true), exactly the `placements` field of the passing `bot` check.
