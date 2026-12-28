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

    def test_openrouter_names_and_backfill(self):
        prices = {"nemotron-3.5-super-vl": {"prompt": "1", "completion": "2"}}
        for name in ("nvidia/nemotron-3.5-super-vl-120b-a12b", "nemotron-3.5-super-vl-free"):
            self.assertIs(tt.price_of(name, prices), prices["nemotron-3.5-super-vl"])
        self.assertIsNone(tt.price_of("big-pickle", prices))
        self.assertEqual(tt.price_of("claude-haiku-5-5", {"claude-haiku-5.5": 1}), 1)
        rows = tt.add_backfill([], [{"date": "d", "source": "claude", "model": "nemotron-3.5-super-vl",
                                     "inputTokens": 3, "outputTokens": 1}], prices)
        self.assertEqual(tt.reprice(rows, prices)[0]["costUsd"], 5)

    def test_claude_cost_and_cache_hit(self):
        def row(model, cost, read, write, source="claude"):
            return {"source": source, "model": model, "costUsd": cost, "totalTokens": 2 + read + write,
                    "inputTokens": 2, "outputTokens": 0, "cacheReadTokens": read,
                    "cacheCreationTokens": write}
        got = tt.claude_models([row("haiku", 0.01, 0, 0), row("opus", 0.2, 40, 58),
                                row("gpt", 9, 1, 1, "codex")])
        self.assertEqual([name for name, _ in got], ["opus", "haiku", "total"])
        self.assertEqual(round(got[0][1]["cacheHit"], 2), 0.4)
        self.assertEqual(got[1][1]["cacheHit"], 0)
        self.assertAlmostEqual(got[2][1]["costUsd"], 0.21)

    def test_amp_thread(self):
        usage = {"timestamp": "2026-01-02T12:00:00Z", "model": "accounts/x/models/glm-5p3-flash",
                 "totalInputTokens": 100, "cacheReadInputTokens": 60, "cacheCreationInputTokens": 10,
                 "outputTokens": 5}
        [e] = tt.amp_usage({"messages": [{"usage": usage}, {}]})
        self.assertEqual((e["model"], e["inputTokens"], e["outputTokens"]), ("glm-5.3-flash", 30, 5))


unittest.main()
