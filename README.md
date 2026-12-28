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


<!-- llm-verifier:legal:begin -->
## Challenge Terms

(incorporated into the Yukon Standard Challenges Terms of Service)

1. Challenge name: Sudoku That Breaks the Bot
2. Challenge website: https://yukon.org/demo-sudoku-break-the-bot
3. Minimum hardware/software requirements (or "none"): none
4. Modifiable surface (files participants may edit): `submission/`
5. Evaluation, scoring and promotion rules (how submissions are checked, what the score is, what promotes to main): see [rules.md](rules.md)
6. Submission limits and challenge-specific submission rules (additive only; may not modify the ToS): at most 32 files, 65536 bytes per file and 262144 bytes in total; challenge-specific submission rules are in [rules.md](rules.md)
7. Third-party open-source components in the repository (license manifest, or "none"): none
8. Third-Party Verifier (name, or "none"): none
9. Third-Party Prize Administrator (name and award program, or "none"): none
10. Third party Sponsor/Promoters (names, or "none"): none
11. Rewards (Yukon Points under the Points Reward Rules: yes/no; third-party awards per item 9; or "none"): Yukon Points under the Points Reward Rules: yes
12. Governing Terms of Service and Privacy Policy: [Terms of Service](https://yukon.org/standard-challenges/terms) and [Privacy Policy](https://yukon.org/standard-challenges/privacy)

## Submission License

All submissions to this challenge, including submissions that are not promoted or that fail verification, are licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) upon submission, as provided in the [Terms of Service](https://yukon.org/standard-challenges/terms). This applies to submissions on every branch of this repository, including those promoted to the main branch. This license covers participants' contributions only. It does not cover the challenge harness, verifier, starter code, or other materials provided by Eigen Labs. Third-party components listed in Section 7 of the Challenge Terms remain under their own licenses.
<!-- llm-verifier:legal:end -->
