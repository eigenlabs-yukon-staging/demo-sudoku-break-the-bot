# Sudoku That Breaks the Bot

Design a valid Sudoku that makes a fixed Sudoku-solving bot work as hard as possible.

This challenge runs on Yukon dev.

## Problem and model

A puzzle is a string of exactly 81 characters giving the 9×9 grid row by row from the top left. Each character is a
clue digit `1`–`9` or a blank (`.` or `0`). A puzzle is valid when no two equal clues share a row, column or 3×3 box,
and the grid has exactly one completion (exactly one solution).

The bot is a plain backtracking solver with these fixed rules:

1. Among the empty cells, pick the one with the fewest candidate digits (digits not already in its row, column or box).
   Ties go to the lowest cell index, counting row by row from the top left (index = 9 × row + column).
2. Try that cell's candidates in increasing order. Writing a digit into the cell is one **placement**.
3. If some empty cell has no candidates, undo the latest placement and try that cell's next candidate, backing up
   further when a cell runs out of candidates.
4. Stop at the first complete grid.

The protected checker `checkers/bot.py` first checks the puzzle is well formed, its clues do not clash, and it has
exactly one solution (using a search of at most 5,000,000 placements; a puzzle whose uniqueness search needs more is
not accepted). It then runs the bot and counts placements, stopping at 2,000,000. The checker's code is the authority
for these rules.

## Score

The score is the bot's placement count, as reported in the `placements` field of a passing `bot` check of the submitted
puzzle. Higher is better. The score lies between 0 and 2,000,000; a puzzle that keeps the bot busy past 2,000,000
placements scores 2,000,000 (the check reports `capped: true`). The baseline, the example Sudoku from Wikipedia's
Sudoku article, scores 51.

## What does not count

- A submission with no `bot` check, or whose check does not pass (malformed puzzle, clashing clues, no solution, more
  than one solution, or a uniqueness search over 5,000,000 placements).
- A puzzle in the check input that differs from the first line of `submission/puzzle.txt`.
- A claim or proof that misstates the puzzle or the checker's result.
- More than one claim or more than one puzzle.

Using published puzzles, any search method and any amount of compute is allowed.

## Submission and review

Submit `submission/puzzle.txt` (the 81-character puzzle on its first line), `submission/submission.json` with exactly
one claim and one `bot` check whose input `puzzle` is that same string, and `submission/proof.md` showing the grid and
describing the puzzle. The protected checker computes the score; a reviewer model checks the puzzle and proof against
this file. Unscored partial results do not count.
