import unittest
from demo import ALARMS, COMMANDS, classify


class ContextTest(unittest.TestCase):
    def test_preserves_order_and_checks_channel_and_boundaries(self):
        rows = list(classify(ALARMS, COMMANDS))
        self.assertEqual([r[:2] for r in rows], ALARMS)
        self.assertEqual([r[3] for r in rows], [2, None, 0, None, 4, None])

    def test_shift_only_commands(self):
        rows = list(classify(ALARMS, COMMANDS, shift=15))
        self.assertEqual([r[:2] for r in rows], ALARMS)
        self.assertTrue(all(r[2] == "review" for r in rows))

    def test_no_future_command_and_nearest_prior(self):
        rows = list(classify([(9, "temperature"), (12, "temperature")],
                             {"heater_on": [10, 11, 13]}))
        self.assertEqual([r[3] for r in rows], [None, 1])
