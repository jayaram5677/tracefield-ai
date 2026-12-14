import unittest
import random
from train import fit, session, score


class ModelTests(unittest.TestCase):
    def test_rare_values_score_higher(self):
        model = fit([[0], [0], [1]])
        self.assertGreater(score(model, [1]), score(model, [0]))

    def test_replay(self):
        rng = random.Random(5677)
        model = fit([session(rng) for _ in range(5000)])
        labels = [1] * 24 + [0] * 376
        rng.shuffle(labels)
        rows = [(session(rng, label), label) for label in labels]
        for cutoff, expected in [(float('inf'), (13, 11)), (9, (21, 16))]:
            alerts = [label for values, label in rows
                      if values[0] >= 5 or score(model, values) >= cutoff]
            self.assertEqual((len(alerts), sum(alerts)), expected)
