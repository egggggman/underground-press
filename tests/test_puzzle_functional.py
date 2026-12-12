import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("vpf", ROOT / "tools/validate_puzzle_functional.py")
vpf = importlib.util.module_from_spec(spec)
sys.modules["vpf"] = vpf
spec.loader.exec_module(vpf)


class SudokuSolverTests(unittest.TestCase):
    def test_published_givens_have_one_solution(self):
        rows = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6", ".6....28.", "...419..5", "....8..79"]
        grid = [[0 if c == "." else int(c) for c in r] for r in rows]
        self.assertEqual(len(vpf.count_solutions(grid)), 1)

    def test_empty_grid_is_ambiguous(self):
        self.assertEqual(len(vpf.count_solutions([[0] * 9 for _ in range(9)])), 2)

    def test_contradictory_givens_have_none(self):
        grid = [[0] * 9 for _ in range(9)]
        grid[0][0] = grid[0][1] = 5
        self.assertEqual(vpf.count_solutions(grid), [])


class FunctionalGateTests(unittest.TestCase):
    def test_all_gates_pass_and_v01_defects_stay_reproducible(self):
        vpf.results.clear()
        self.assertEqual(vpf.main(), 0)
        gates = {g for _, g, _, _ in vpf.results}
        self.assertTrue({"G1", "G2", "G3", "G4", "G5", "G6", "REG", "STATUS"} <= gates)


if __name__ == "__main__":
    unittest.main()
