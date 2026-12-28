# Sudoku That Breaks the Bot

Flip Sudoku around: instead of solving puzzles, design one that a robot hates. A fixed backtracking bot fills the
empty cell with the fewest options first, tries digits in increasing order and backs up on dead ends. Submit a valid
Sudoku (exactly one solution) and your score is how many digits the bot writes before it finishes. Higher is better,
capped at 2,000,000. The baseline, Wikipedia's example Sudoku, scores 51.

Put the puzzle (81 characters, row by row, `.` for blanks) on the first line of `submission/puzzle.txt` and as the
`puzzle` input of the `bot` check in `submission/submission.json`, with one claim, and show the grid in
`submission/proof.md`. See `rules.md`.
You can run the checker locally: `python3 -c 'import json;print(json.dumps({"puzzle":open("submission/puzzle.txt").readline().strip()}))' | python3 checkers/bot.py`.
<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
