import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(core.pass_at_k(10, 10, 1), 1.0)

if __name__ == "__main__":
    unittest.main()
