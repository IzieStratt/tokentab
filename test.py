import importlib.machinery, importlib.util, unittest
loader = importlib.machinery.SourceFileLoader("tt", "tokentab")
tt = importlib.util.module_from_spec(importlib.util.spec_from_loader("tt", loader))
loader.exec_module(tt)


class Rows(unittest.TestCase):
    def test_codex_shape_splits_day_cost(self):
        rows = tt.rows_for("codex", [{"date": "2026-01-01", "costUSD": 3, "totalTokens": 30,
                                      "models": {"a": {"inputTokens": 10, "totalTokens": 10},
                                                 "b": {"inputTokens": 20, "totalTokens": 20}}}])
        self.assertEqual([r["costUsd"] for r in rows], [1, 2])

    def test_never_lowers_profile(self):
        rows = [{"date": "d", "model": "m", "totalTokens": 5}]
        self.assertEqual(tt.never_lower(rows, {("d", "m"): 6}), ([], 1))
        self.assertEqual(tt.never_lower(rows, {("d", "m"): 5}), (rows, 0))


unittest.main()
