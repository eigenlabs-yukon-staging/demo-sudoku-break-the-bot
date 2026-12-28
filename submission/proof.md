# Baseline: the Wikipedia example Sudoku

Puzzle (row by row, `.` = blank):

```
53..7....
6..195...
.98....6.
8...6...3
4..8.3..1
7...2...6
.6....28.
...419..5
....8..79
```

This is the example puzzle from Wikipedia's Sudoku article. It has 30 clues, no two clues clash, and it has exactly
one solution. It is an easy newspaper-style puzzle: almost every step of the bot's search finds a cell with only one
candidate, so the bot fills the 51 empty cells with 51 placements and never backtracks.

The protected `bot` check of this puzzle passes with `placements` = 51, which is the claimed score.
