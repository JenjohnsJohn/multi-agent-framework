import unittest
import app


class Tests(unittest.TestCase):
    def test_dependencies(self):
        from graphlib import CycleError
        deps = {"draft": (), "check": ("draft",)}
        agents = {"draft": lambda _: "tea", "check": lambda x: len(x["draft"])}
        self.assertEqual(app.run(deps, agents, 2)["check"], 3)
        with self.assertRaises(ValueError):
            app.run(deps, agents, 1)
        with self.assertRaises(CycleError):
            app.run({"x": ("x",)}, {"x": str}, 1)
