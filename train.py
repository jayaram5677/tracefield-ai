"""Fit a one-class categorical density model and export an offline hunt lab."""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).parent


def session(rng, incident=False):
    # Successful sign-in with context from the preceding ten minutes.
    failures = rng.choices([0, 1, 3, 6], [35, 15, 15, 35] if incident else [80, 15, 4, 1])[0]
    rates = (.75, .65, .6) if incident else (.07, .12, .06)
    return [failures, *(int(rng.random() < rate) for rate in rates)]


def fit(rows):
    """Learn per-feature surprisal in bits with add-one smoothing."""
    model = []
    for column in zip(*rows):
        values = set(column)
        total = len(column) + len(values)
        model.append({v: round(-math.log2((column.count(v) + 1) / total), 4)
                      for v in values})
    return model


def score(model, values):
    return sum(feature[value] for feature, value in zip(model, values))


def build():
    rng = random.Random(5677)
    model = fit([session(rng) for _ in range(5000)])
    labels = [1] * 24 + [0] * 376
    rng.shuffle(labels)
    events = [session(rng, label) + [label] for label in labels]
    for name, cutoff in [('Rule', None), ('Hybrid', 9)]:
        alerts = [row for row in events if row[0] >= 5 or
                  (cutoff is not None and score(model, row[:4]) >= cutoff)]
        print(name, len(alerts), 'alerts,', sum(row[4] for row in alerts), 'true positives')
    template = (ROOT / 'dashboard.html').read_text()
    data = json.dumps([model, events], separators=(',', ':'))
    (ROOT / 'index.html').write_text(template.replace('MODEL_DATA', data))


if __name__ == '__main__':
    build()
