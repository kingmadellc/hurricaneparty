import test_zero
import unittest


class Regression(unittest.TestCase):
    setUp = test_zero.Zero.setUp
    run_log = test_zero.Zero.run_log

    def test_separator(self):
        self.assertNotEqual(self.run_log(log="1+2").returncode, 0)

    def test_reference(self):
        from baseline import literal
        import json
        frames = list(literal())
        self.assertEqual(len(frames), 240)
        self.assertEqual(frames, [json.loads(line) for line in self.run_log().stdout.splitlines()])
