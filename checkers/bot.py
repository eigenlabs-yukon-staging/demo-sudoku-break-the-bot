"""Sudoku That Breaks the Bot: protected checker.

Input {"puzzle": 81 chars, row by row, digits 1-9 for clues and '.' or '0' for blanks}.
1. The puzzle must be well formed, its clues must not clash, and it must have exactly one solution.
2. The bot solves it: repeatedly pick the empty cell with the fewest candidate digits (ties: the
   lowest cell index, row by row from the top left), try its candidates in increasing order, and back
   up on a dead end. Every digit the bot writes into a cell counts as one placement. The bot stops
   at its first complete grid. Score = placements, capped at CAP.
"""
import json, os, sys

CAP = 2_000_000             # score ceiling: the bot stops counting here
UNIQ_LIMIT = 5_000_000      # node budget for the uniqueness search
BOX = [(i // 27) * 3 + (i % 9) // 3 for i in range(81)]
ROW = [i // 9 for i in range(81)]
COL = [i % 9 for i in range(81)]
POP = [bin(m).count("1") for m in range(1024)]
BITS = [[v for v in range(1, 10) if m >> v & 1] for m in range(1024)]


class Budget(Exception):
    pass


def search(g, R, C, B, limit, stop_at):
    """Depth-first search with the bot's rules. Returns (solutions found, placements).
    Stops after stop_at solutions; raises Budget past limit placements."""
    empty = [i for i in range(81) if not g[i]]
    nodes = 0
    sols = 0
    # explicit stack of (cell, remaining candidate list)
    stack = []
    while True:
        # choose cell
        best, bc, bm = -1, 10, 0
        for i in empty:
            if not g[i]:
                m = ~(R[ROW[i]] | C[COL[i]] | B[BOX[i]]) & 0x3FE
                c = POP[m]
                if c < bc:
                    best, bc, bm = i, c, m
                    if c == 0:
                        break
        if best < 0:
            sols += 1
            if sols >= stop_at:
                return sols, nodes
            cands = []
        else:
            cands = BITS[bm]
            if cands:
                stack.append([best, cands, 0])
        # advance: place next candidate, backtracking as needed
        while True:
            if not stack:
                return sols, nodes
            top = stack[-1]
            i, cs, k = top
            if k:
                m = 1 << g[i]
                R[ROW[i]] ^= m; C[COL[i]] ^= m; B[BOX[i]] ^= m; g[i] = 0
            if k < len(cs):
                v = cs[k]; top[2] = k + 1
                m = 1 << v
                g[i] = v; R[ROW[i]] |= m; C[COL[i]] |= m; B[BOX[i]] |= m
                nodes += 1
                if nodes >= limit:
                    raise Budget()
                break
            stack.pop()


def setup(p):
    if not isinstance(p, str) or len(p) != 81 or any(ch not in ".0123456789" for ch in p):
        raise ValueError("puzzle must be exactly 81 characters from 1-9, '.' and '0'")
    g = [0 if ch in ".0" else int(ch) for ch in p]
    R, C, B = [0] * 9, [0] * 9, [0] * 9
    for i, v in enumerate(g):
        if v:
            m = 1 << v
            if (R[ROW[i]] | C[COL[i]] | B[BOX[i]]) & m:
                raise ValueError("clue %d at row %d column %d clashes with another clue" % (v, ROW[i] + 1, COL[i] + 1))
            R[ROW[i]] |= m; C[COL[i]] |= m; B[BOX[i]] |= m
    return g, R, C, B


def evaluate(p):
    res = {"passed": False, "placements": 0, "clues": 0, "capped": False, "error": ""}
    try:
        g, R, C, B = setup(p)
        res["clues"] = sum(1 for v in g if v)
        try:
            sols, _ = search(*setup(p), UNIQ_LIMIT, 2)
        except Budget:
            raise ValueError("uniqueness search exceeded %d placements; puzzle not accepted" % UNIQ_LIMIT)
        if sols != 1:
            raise ValueError("puzzle has no solution" if sols == 0 else "puzzle has more than one solution")
        try:
            _, nodes = search(g, R, C, B, CAP, 1)
        except Budget:
            nodes, res["capped"] = CAP, True
        res.update(passed=True, placements=nodes)
    except Exception as e:
        res["error"] = (type(e).__name__ + ": " + str(e))[:300]
    return res


def main():
    p = json.load(sys.stdin)["puzzle"]
    os.write(1, (json.dumps(evaluate(p)) + "\n").encode())


if __name__ == "__main__":
    main()
